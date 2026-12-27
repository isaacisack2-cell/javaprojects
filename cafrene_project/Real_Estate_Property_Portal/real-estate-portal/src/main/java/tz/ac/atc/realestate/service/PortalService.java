package tz.ac.atc.realestate.service;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import tz.ac.atc.realestate.model.*;
import tz.ac.atc.realestate.repository.*;
import java.time.LocalDateTime;
import java.util.*;

@Service
@Transactional
public class PortalService {
    private final UserRepository users;
    private final PropertyRepository properties;
    private final ListingRepository listings;
    private final BidRepository bids;
    private final VirtualTourRepository tours;
    private final TourBookingRepository bookings;
    private final FavoriteRepository favorites;
    private final NotificationRepository notifications;

    public PortalService(UserRepository users, PropertyRepository properties, ListingRepository listings,
                         BidRepository bids, VirtualTourRepository tours, TourBookingRepository bookings,
                         FavoriteRepository favorites, NotificationRepository notifications) {
        this.users = users; this.properties = properties; this.listings = listings; this.bids = bids;
        this.tours = tours; this.bookings = bookings; this.favorites = favorites; this.notifications = notifications;
    }

    public User currentUser(Long id) { return users.findById(id).orElseThrow(() -> new RuntimeException("User not found")); }
    public User userByEmail(String email) { return users.findByEmail(email).orElseThrow(() -> new RuntimeException("User not found")); }
    public List<Listing> publicListings() { return listings.findAll().stream().filter(l -> l.getStatus() == ListingStatus.ACTIVE || l.getStatus() == ListingStatus.APPROVED).toList(); }
    public Listing listing(Long id) { return listings.findById(id).orElseThrow(() -> new RuntimeException("Listing not found")); }
    public Property property(Long id) { return properties.findById(id).orElseThrow(() -> new RuntimeException("Property not found")); }
    public VirtualTour tour(Long id) { return tours.findById(id).orElseThrow(() -> new RuntimeException("Tour not found")); }

    public Property createProperty(User seller, Property p) {
        if (seller.getRole() != UserRole.SELLER && seller.getRole() != UserRole.ADMIN) throw new RuntimeException("Only sellers can create property listings");
        p.setSeller(seller);
        Property saved = properties.save(p);
        listings.save(new Listing(saved));
        notifyUser(seller, "Your property has been submitted and is waiting for admin approval.");
        return saved;
    }

    public Property updateProperty(User user, Long id, Property input) {
        Property p = property(id);
        if (!p.getSeller().getId().equals(user.getId()) && user.getRole() != UserRole.ADMIN) throw new RuntimeException("You cannot edit this property");
        p.setTitle(input.getTitle()); p.setDescription(input.getDescription()); p.setLocation(input.getLocation());
        p.setPrice(input.getPrice()); p.setBedrooms(input.getBedrooms()); p.setBathrooms(input.getBathrooms());
        p.setPropertyType(input.getPropertyType()); p.setCoverImageUrl(input.getCoverImageUrl());
        return properties.save(p);
    }

    public List<Property> search(String q, String type, Double min, Double max) {
        return publicListings().stream().map(Listing::getProperty)
            .filter(p -> q == null || q.isBlank() || (p.getTitle()+" "+p.getLocation()+" "+p.getDescription()).toLowerCase().contains(q.toLowerCase()))
            .filter(p -> type == null || type.isBlank() || p.getPropertyType().name().equalsIgnoreCase(type))
            .filter(p -> min == null || p.getPrice() >= min)
            .filter(p -> max == null || p.getPrice() <= max).toList();
    }

    public Listing moderate(User admin, Long listingId, ListingStatus status) {
        requireAdmin(admin);
        Listing l = listing(listingId);
        if (status != ListingStatus.APPROVED && status != ListingStatus.REJECTED && status != ListingStatus.ACTIVE) throw new RuntimeException("Invalid moderation status");
        l.setStatus(status);
        notifyUser(l.getProperty().getSeller(), "Your listing '" + l.getProperty().getTitle() + "' status is now " + status + ".");
        return listings.save(l);
    }

    public Bid placeBid(User buyer, Long listingId, double amount) {
        if (buyer.getRole() != UserRole.BUYER) throw new RuntimeException("Only buyers can place bids");
        Listing l = listing(listingId);
        if (l.getStatus() != ListingStatus.ACTIVE && l.getStatus() != ListingStatus.APPROVED) throw new RuntimeException("This listing is not open for bidding");
        if (!l.isBiddingEnabled()) throw new RuntimeException("Bidding is disabled for this listing");
        if (amount <= 0) throw new RuntimeException("Bid amount must be greater than zero");
        if (l.getProperty().getSeller().getId().equals(buyer.getId())) throw new RuntimeException("You cannot bid on your own property");
        Bid bid = bids.save(new Bid(l, buyer, amount));
        notifyUser(l.getProperty().getSeller(), "You received a new bid of TZS " + amount + ".");
        return bid;
    }

    public Bid decideBid(User seller, Long bidId, boolean accept) {
        Bid b = bids.findById(bidId).orElseThrow(() -> new RuntimeException("Bid not found"));
        if (!b.getListing().getProperty().getSeller().getId().equals(seller.getId()) && seller.getRole() != UserRole.ADMIN)
            throw new RuntimeException("Only the property owner can decide this bid");
        if (b.getStatus() != BidStatus.PENDING) throw new RuntimeException("This bid has already been processed");
        b.setStatus(accept ? BidStatus.ACCEPTED : BidStatus.REJECTED);
        if (accept) {
            b.getListing().setStatus(ListingStatus.SOLD);
            listings.save(b.getListing());
            notifyUser(b.getBuyer(), "Your bid was accepted.");
        } else notifyUser(b.getBuyer(), "Your bid was rejected.");
        return bids.save(b);
    }

    public VirtualTour addTour(User seller, Long propertyId, VirtualTour input) {
        Property p = property(propertyId);
        if (!p.getSeller().getId().equals(seller.getId()) && seller.getRole() != UserRole.ADMIN) throw new RuntimeException("You do not own this property");
        return tours.save(new VirtualTour(p, input.getTitle(), input.getDescription(), input.getTourType(), input.getTourUrl()));
    }

    public TourBooking bookTour(User buyer, Long tourId, LocalDateTime when) {
        if (buyer.getRole() != UserRole.BUYER) throw new RuntimeException("Only buyers can book tours");
        return bookings.save(new TourBooking(tour(tourId), buyer, when));
    }

    public Favorite addFavorite(User buyer, Long propertyId) {
        Property p = property(propertyId);
        if (favorites.existsByBuyerIdAndPropertyId(buyer.getId(), propertyId)) throw new RuntimeException("Already in favorites");
        return favorites.save(new Favorite(buyer, p));
    }
    public void removeFavorite(User buyer, Long propertyId) {
        Favorite f = favorites.findByBuyerIdAndPropertyId(buyer.getId(), propertyId).orElseThrow(() -> new RuntimeException("Favorite not found"));
        favorites.delete(f);
    }
    public void notifyUser(User user, String message) { notifications.save(new Notification(user, message)); }
    public List<Notification> myNotifications(User user) { return notifications.findByUserIdOrderByCreatedAtDesc(user.getId()); }
    public List<Property> myProperties(User user) { return properties.findBySellerId(user.getId()); }
    public List<Bid> myBids(User user) { return bids.findByBuyerId(user.getId()); }
    public List<Bid> bidsForSeller(User user) {
        return bids.findAll().stream().filter(b -> b.getListing().getProperty().getSeller().getId().equals(user.getId())).toList();
    }
    public List<TourBooking> myBookings(User user) { return bookings.findByBuyerId(user.getId()); }
    public List<Favorite> myFavorites(User user) { return favorites.findByBuyerId(user.getId()); }
    public List<Listing> allListings(User admin) { requireAdmin(admin); return listings.findAll(); }
    public List<User> allUsers(User admin) { requireAdmin(admin); return users.findAll(); }
    private void requireAdmin(User user) { if (user.getRole() != UserRole.ADMIN) throw new RuntimeException("Administrator access required"); }
}
