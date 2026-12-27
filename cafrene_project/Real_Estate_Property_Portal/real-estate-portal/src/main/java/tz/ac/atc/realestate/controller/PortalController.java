package tz.ac.atc.realestate.controller;

import jakarta.servlet.http.HttpSession;
import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import org.springframework.web.bind.annotation.*;
import tz.ac.atc.realestate.model.*;
import tz.ac.atc.realestate.repository.*;
import tz.ac.atc.realestate.service.PortalService;
import java.time.LocalDateTime;
import java.util.*;

@RestController
@RequestMapping("/api")
public class PortalController {
    private final PortalService service;
    private final UserRepository users;
    private final ListingRepository listings;
    private final BidRepository bids;
    private final VirtualTourRepository tours;
    public PortalController(PortalService service, UserRepository users, ListingRepository listings,
                            BidRepository bids, VirtualTourRepository tours) {
        this.service = service; this.users = users; this.listings = listings; this.bids = bids; this.tours = tours;
    }
    private User current(HttpSession s) {
        Object id = s.getAttribute("userId");
        if (id == null) throw new RuntimeException("Please log in first");
        return users.findById((Long) id).orElseThrow(() -> new RuntimeException("User not found"));
    }
    public record BidRequest(@Positive double amount) {}
    public record TourRequest(@NotBlank String title, String description, TourType tourType, @NotBlank String tourUrl) {}
    public record BookingRequest(@NotNull LocalDateTime preferredDateTime) {}
    public record StatusRequest(@NotNull ListingStatus status) {}

    @GetMapping("/listings")
    public List<Listing> listings() { return service.publicListings(); }

    @GetMapping("/properties/search")
    public List<Property> search(@RequestParam(required=false) String q,
                                 @RequestParam(required=false) String type,
                                 @RequestParam(required=false) Double min,
                                 @RequestParam(required=false) Double max) {
        return service.search(q, type, min, max);
    }

    @GetMapping("/properties/{id}")
    public Property property(@PathVariable Long id) { return service.property(id); }

    @PostMapping("/properties")
    public Property createProperty(@Valid @RequestBody Property p, HttpSession s) {
        return service.createProperty(current(s), p);
    }

    @PutMapping("/properties/{id}")
    public Property updateProperty(@PathVariable Long id, @RequestBody Property p, HttpSession s) {
        return service.updateProperty(current(s), id, p);
    }

    @GetMapping("/my/properties")
    public List<Property> myProperties(HttpSession s) { return service.myProperties(current(s)); }

    @PostMapping("/listings/{id}/bids")
    public Bid placeBid(@PathVariable Long id, @Valid @RequestBody BidRequest r, HttpSession s) {
        return service.placeBid(current(s), id, r.amount());
    }

    @GetMapping("/my/bids")
    public List<Bid> myBids(HttpSession s) { return service.myBids(current(s)); }

    @GetMapping("/seller/bids")
    public List<Bid> sellerBids(HttpSession s) { return service.bidsForSeller(current(s)); }

    @PostMapping("/bids/{id}/accept")
    public Bid acceptBid(@PathVariable Long id, HttpSession s) { return service.decideBid(current(s), id, true); }

    @PostMapping("/bids/{id}/reject")
    public Bid rejectBid(@PathVariable Long id, HttpSession s) { return service.decideBid(current(s), id, false); }

    @PostMapping("/properties/{id}/tours")
    public VirtualTour addTour(@PathVariable Long id, @Valid @RequestBody TourRequest r, HttpSession s) {
        VirtualTour v = new VirtualTour();
        v.setTitle(r.title());
        v.setDescription(r.description());
        v.setTourType(r.tourType() == null ? TourType.VIDEO : r.tourType());
        v.setTourUrl(r.tourUrl());
        return service.addTour(current(s), id, v);
    }

    @GetMapping("/properties/{id}/tours")
    public List<VirtualTour> tours(@PathVariable Long id) { return tours.findByPropertyId(id); }

    @PostMapping("/tours/{id}/bookings")
    public TourBooking book(@PathVariable Long id, @Valid @RequestBody BookingRequest r, HttpSession s) {
        return service.bookTour(current(s), id, r.preferredDateTime());
    }

    @GetMapping("/my/bookings")
    public List<TourBooking> bookings(HttpSession s) { return service.myBookings(current(s)); }

    @PostMapping("/properties/{id}/favorites")
    public Favorite favorite(@PathVariable Long id, HttpSession s) { return service.addFavorite(current(s), id); }

    @DeleteMapping("/properties/{id}/favorites")
    public Map<String,String> unfavorite(@PathVariable Long id, HttpSession s) {
        service.removeFavorite(current(s), id); return Map.of("message","Removed from favorites");
    }

    @GetMapping("/my/favorites")
    public List<Favorite> favorites(HttpSession s) { return service.myFavorites(current(s)); }

    @GetMapping("/my/notifications")
    public List<Notification> notifications(HttpSession s) { return service.myNotifications(current(s)); }

    @GetMapping("/admin/users")
    public List<AuthController.UserView> users(HttpSession s) {
        return service.allUsers(current(s)).stream().map(u -> new AuthController.UserView(u.getId(),u.getFullName(),u.getEmail(),u.getPhone(),u.getRole())).toList();
    }

    @GetMapping("/admin/listings")
    public List<Listing> allListings(HttpSession s) { return service.allListings(current(s)); }

    @PostMapping("/admin/listings/{id}/status")
    public Listing moderate(@PathVariable Long id, @Valid @RequestBody StatusRequest r, HttpSession s) {
        return service.moderate(current(s), id, r.status());
    }
}
