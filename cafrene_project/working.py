from pathlib import Path
import os, textwrap, zipfile, json

base = Path("/mnt/data/real-estate-portal")
files = {}

def add(path, content):
    files[path] = textwrap.dedent(content).lstrip()

add("pom.xml", """
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <groupId>tz.ac.atc</groupId>
    <artifactId>real-estate-portal</artifactId>
    <version>1.0.0</version>
    <name>Real Estate Property Listing, Bidding, and Virtual Tour Portal</name>
    <description>Academic real estate portal built with Spring Boot and MySQL</description>
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>3.5.9</version>
        <relativePath/>
    </parent>
    <properties>
        <java.version>21</java.version>
    </properties>
    <dependencies>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-web</artifactId></dependency>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-data-jpa</artifactId></dependency>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-validation</artifactId></dependency>
        <dependency><groupId>org.springframework.security</groupId><artifactId>spring-security-crypto</artifactId></dependency>
        <dependency><groupId>com.mysql</groupId><artifactId>mysql-connector-j</artifactId><scope>runtime</scope></dependency>
        <dependency><groupId>com.h2database</groupId><artifactId>h2</artifactId><scope>runtime</scope></dependency>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-test</artifactId><scope>test</scope></dependency>
    </dependencies>
    <build>
        <plugins>
            <plugin><groupId>org.springframework.boot</groupId><artifactId>spring-boot-maven-plugin</artifactId></plugin>
        </plugins>
    </build>
</project>
""")

add(".gitignore", """
target/
.idea/
.vscode/
*.iml
.DS_Store
uploads/*
!uploads/.gitkeep
.env
""")
add("src/main/java/tz/ac/atc/realestate/RealEstatePortalApplication.java", """
package tz.ac.atc.realestate;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class RealEstatePortalApplication {
    public static void main(String[] args) {
        SpringApplication.run(RealEstatePortalApplication.class, args);
    }
}
""")
add("src/main/java/tz/ac/atc/realestate/config/AppConfig.java", """
package tz.ac.atc.realestate.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;

@Configuration
public class AppConfig {
    @Bean
    public PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder();
    }
}
""")
add("src/main/java/tz/ac/atc/realestate/model/UserRole.java", """
package tz.ac.atc.realestate.model;

public enum UserRole {
    BUYER, SELLER, ADMIN
}
""")
add("src/main/java/tz/ac/atc/realestate/model/PropertyType.java", """
package tz.ac.atc.realestate.model;

public enum PropertyType {
    HOUSE, APARTMENT, LAND, COMMERCIAL
}
""")
add("src/main/java/tz/ac/atc/realestate/model/ListingStatus.java", """
package tz.ac.atc.realestate.model;

public enum ListingStatus {
    PENDING, APPROVED, REJECTED, ACTIVE, SOLD, RENTED, CLOSED
}
""")
add("src/main/java/tz/ac/atc/realestate/model/BidStatus.java", """
package tz.ac.atc.realestate.model;

public enum BidStatus {
    PENDING, ACCEPTED, REJECTED, WITHDRAWN
}
""")
add("src/main/java/tz/ac/atc/realestate/model/TourType.java", """
package tz.ac.atc.realestate.model;

public enum TourType {
    VIDEO, PANORAMIC_360, INTERACTIVE_3D
}
""")
add("src/main/java/tz/ac/atc/realestate/model/User.java", """
package tz.ac.atc.realestate.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "users")
public class User {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @Column(nullable = false, length = 100)
    private String fullName;
    @Column(nullable = false, unique = true, length = 140)
    private String email;
    @Column(nullable = false)
    private String passwordHash;
    private String phone;
    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 20)
    private UserRole role;
    private LocalDateTime createdAt = LocalDateTime.now();

    public User() {}
    public User(String fullName, String email, String passwordHash, String phone, UserRole role) {
        this.fullName = fullName; this.email = email; this.passwordHash = passwordHash;
        this.phone = phone; this.role = role;
    }
    public Long getId() { return id; }
    public String getFullName() { return fullName; }
    public void setFullName(String fullName) { this.fullName = fullName; }
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    public String getPasswordHash() { return passwordHash; }
    public void setPasswordHash(String passwordHash) { this.passwordHash = passwordHash; }
    public String getPhone() { return phone; }
    public void setPhone(String phone) { this.phone = phone; }
    public UserRole getRole() { return role; }
    public void setRole(UserRole role) { this.role = role; }
    public LocalDateTime getCreatedAt() { return createdAt; }
}
""")
add("src/main/java/tz/ac/atc/realestate/model/Property.java", """
package tz.ac.atc.realestate.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "properties")
public class Property {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @Column(nullable = false, length = 140)
    private String title;
    @Column(nullable = false, length = 3000)
    private String description;
    @Column(nullable = false, length = 180)
    private String location;
    @Column(nullable = false)
    private double price;
    private int bedrooms;
    private int bathrooms;
    @Enumerated(EnumType.STRING)
    @Column(nullable = false)
    private PropertyType propertyType;
    private String coverImageUrl;
    private LocalDateTime createdAt = LocalDateTime.now();
    @ManyToOne(optional = false, fetch = FetchType.LAZY)
    @JoinColumn(name = "seller_id")
    private User seller;

    public Property() {}
    public Long getId() { return id; }
    public String getTitle() { return title; }
    public void setTitle(String title) { this.title = title; }
    public String getDescription() { return description; }
    public void setDescription(String description) { this.description = description; }
    public String getLocation() { return location; }
    public void setLocation(String location) { this.location = location; }
    public double getPrice() { return price; }
    public void setPrice(double price) { this.price = price; }
    public int getBedrooms() { return bedrooms; }
    public void setBedrooms(int bedrooms) { this.bedrooms = bedrooms; }
    public int getBathrooms() { return bathrooms; }
    public void setBathrooms(int bathrooms) { this.bathrooms = bathrooms; }
    public PropertyType getPropertyType() { return propertyType; }
    public void setPropertyType(PropertyType propertyType) { this.propertyType = propertyType; }
    public String getCoverImageUrl() { return coverImageUrl; }
    public void setCoverImageUrl(String coverImageUrl) { this.coverImageUrl = coverImageUrl; }
    public LocalDateTime getCreatedAt() { return createdAt; }
    public User getSeller() { return seller; }
    public void setSeller(User seller) { this.seller = seller; }
}
""")
add("src/main/java/tz/ac/atc/realestate/model/Listing.java", """
package tz.ac.atc.realestate.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "listings")
public class Listing {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @OneToOne(optional = false)
    @JoinColumn(name = "property_id", unique = true)
    private Property property;
    @Enumerated(EnumType.STRING)
    @Column(nullable = false)
    private ListingStatus status = ListingStatus.PENDING;
    private boolean biddingEnabled = true;
    private LocalDateTime listedAt = LocalDateTime.now();

    public Listing() {}
    public Listing(Property property) { this.property = property; }
    public Long getId() { return id; }
    public Property getProperty() { return property; }
    public void setProperty(Property property) { this.property = property; }
    public ListingStatus getStatus() { return status; }
    public void setStatus(ListingStatus status) { this.status = status; }
    public boolean isBiddingEnabled() { return biddingEnabled; }
    public void setBiddingEnabled(boolean biddingEnabled) { this.biddingEnabled = biddingEnabled; }
    public LocalDateTime getListedAt() { return listedAt; }
}
""")
add("src/main/java/tz/ac/atc/realestate/model/Bid.java", """
package tz.ac.atc.realestate.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "bids")
public class Bid {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @ManyToOne(optional = false) @JoinColumn(name = "listing_id")
    private Listing listing;
    @ManyToOne(optional = false) @JoinColumn(name = "buyer_id")
    private User buyer;
    @Column(nullable = false)
    private double amount;
    @Enumerated(EnumType.STRING)
    private BidStatus status = BidStatus.PENDING;
    private LocalDateTime createdAt = LocalDateTime.now();

    public Bid() {}
    public Bid(Listing listing, User buyer, double amount) { this.listing = listing; this.buyer = buyer; this.amount = amount; }
    public Long getId() { return id; }
    public Listing getListing() { return listing; }
    public User getBuyer() { return buyer; }
    public double getAmount() { return amount; }
    public BidStatus getStatus() { return status; }
    public void setStatus(BidStatus status) { this.status = status; }
    public LocalDateTime getCreatedAt() { return createdAt; }
}
""")
add("src/main/java/tz/ac/atc/realestate/model/VirtualTour.java", """
package tz.ac.atc.realestate.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "virtual_tours")
public class VirtualTour {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @ManyToOne(optional = false) @JoinColumn(name = "property_id")
    private Property property;
    @Column(nullable = false)
    private String title;
    @Column(length = 1000)
    private String description;
    @Enumerated(EnumType.STRING)
    private TourType tourType;
    @Column(nullable = false, length = 1000)
    private String tourUrl;
    private LocalDateTime createdAt = LocalDateTime.now();

    public VirtualTour() {}
    public VirtualTour(Property property, String title, String description, TourType tourType, String tourUrl) {
        this.property = property; this.title = title; this.description = description;
        this.tourType = tourType; this.tourUrl = tourUrl;
    }
    public Long getId() { return id; }
    public Property getProperty() { return property; }
    public String getTitle() { return title; }
    public String getDescription() { return description; }
    public TourType getTourType() { return tourType; }
    public String getTourUrl() { return tourUrl; }
    public void setTitle(String title) { this.title = title; }
    public void setDescription(String description) { this.description = description; }
    public void setTourType(TourType tourType) { this.tourType = tourType; }
    public void setTourUrl(String tourUrl) { this.tourUrl = tourUrl; }
}
""")
add("src/main/java/tz/ac/atc/realestate/model/TourBooking.java", """
package tz.ac.atc.realestate.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "tour_bookings")
public class TourBooking {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @ManyToOne(optional = false) @JoinColumn(name = "tour_id")
    private VirtualTour tour;
    @ManyToOne(optional = false) @JoinColumn(name = "buyer_id")
    private User buyer;
    private LocalDateTime requestedAt = LocalDateTime.now();
    private LocalDateTime preferredDateTime;
    @Column(nullable = false)
    private String status = "PENDING";

    public TourBooking() {}
    public TourBooking(VirtualTour tour, User buyer, LocalDateTime preferredDateTime) {
        this.tour = tour; this.buyer = buyer; this.preferredDateTime = preferredDateTime;
    }
    public Long getId() { return id; }
    public VirtualTour getTour() { return tour; }
    public User getBuyer() { return buyer; }
    public LocalDateTime getPreferredDateTime() { return preferredDateTime; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
}
""")
add("src/main/java/tz/ac/atc/realestate/model/Favorite.java", """
package tz.ac.atc.realestate.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "favorites", uniqueConstraints = @UniqueConstraint(columnNames = {"buyer_id", "property_id"}))
public class Favorite {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @ManyToOne(optional = false) @JoinColumn(name = "buyer_id")
    private User buyer;
    @ManyToOne(optional = false) @JoinColumn(name = "property_id")
    private Property property;
    private LocalDateTime createdAt = LocalDateTime.now();

    public Favorite() {}
    public Favorite(User buyer, Property property) { this.buyer = buyer; this.property = property; }
    public Long getId() { return id; }
    public User getBuyer() { return buyer; }
    public Property getProperty() { return property; }
}
""")
add("src/main/java/tz/ac/atc/realestate/model/Notification.java", """
package tz.ac.atc.realestate.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "notifications")
public class Notification {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    @ManyToOne(optional = false) @JoinColumn(name = "user_id")
    private User user;
    @Column(nullable = false, length = 500)
    private String message;
    private boolean read = false;
    private LocalDateTime createdAt = LocalDateTime.now();

    public Notification() {}
    public Notification(User user, String message) { this.user = user; this.message = message; }
    public Long getId() { return id; }
    public User getUser() { return user; }
    public String getMessage() { return message; }
    public boolean isRead() { return read; }
    public void setRead(boolean read) { this.read = read; }
    public LocalDateTime getCreatedAt() { return createdAt; }
}
""")

repos = {
"UserRepository": "User findByEmail(String email); boolean existsByEmail(String email);",
"PropertyRepository": "List<Property> findBySellerId(Long sellerId);",
"ListingRepository": "Optional<Listing> findByPropertyId(Long propertyId); List<Listing> findByStatus(ListingStatus status);",
"BidRepository": "List<Bid> findByListingId(Long listingId); List<Bid> findByBuyerId(Long buyerId);",
"VirtualTourRepository": "List<VirtualTour> findByPropertyId(Long propertyId);",
"TourBookingRepository": "List<TourBooking> findByBuyerId(Long buyerId);",
"FavoriteRepository": "boolean existsByBuyerIdAndPropertyId(Long buyerId, Long propertyId); List<Favorite> findByBuyerId(Long buyerId); Optional<Favorite> findByBuyerIdAndPropertyId(Long buyerId, Long propertyId);",
"NotificationRepository": "List<Notification> findByUserIdOrderByCreatedAtDesc(Long userId);"
}
for name, methods in repos.items():
    entity = name.replace("Repository","")
    add(f"src/main/java/tz/ac/atc/realestate/repository/{name}.java", f"""
package tz.ac.atc.realestate.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tz.ac.atc.realestate.model.*;
import java.util.*;

public interface {name} extends JpaRepository<{entity}, Long> {{
    {methods}
}}
""")

add("src/main/java/tz/ac/atc/realestate/service/PortalService.java", """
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
""")
add("src/main/java/tz/ac/atc/realestate/controller/AuthController.java", """
package tz.ac.atc.realestate.controller;

import jakarta.servlet.http.HttpSession;
import jakarta.validation.Valid;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;
import tz.ac.atc.realestate.model.*;
import tz.ac.atc.realestate.repository.UserRepository;
import java.util.Map;

@RestController
@RequestMapping("/api/auth")
public class AuthController {
    private final UserRepository users;
    private final PasswordEncoder encoder;
    public AuthController(UserRepository users, PasswordEncoder encoder) { this.users = users; this.encoder = encoder; }

    public record RegisterRequest(@NotBlank String fullName, @Email @NotBlank String email,
                                  @NotBlank String password, String phone, UserRole role) {}
    public record LoginRequest(@Email @NotBlank String email, @NotBlank String password) {}
    public record UserView(Long id, String fullName, String email, String phone, UserRole role) {
        static UserView of(User u) { return new UserView(u.getId(), u.getFullName(), u.getEmail(), u.getPhone(), u.getRole()); }
    }

    @PostMapping("/register")
    public UserView register(@Valid @RequestBody RegisterRequest r) {
        if (users.existsByEmail(r.email().toLowerCase())) throw new RuntimeException("Email is already registered");
        UserRole role = r.role() == null ? UserRole.BUYER : r.role();
        if (role == UserRole.ADMIN) throw new RuntimeException("Admin accounts are created by the system administrator");
        User u = new User(r.fullName(), r.email().toLowerCase(), encoder.encode(r.password()), r.phone(), role);
        return UserView.of(users.save(u));
    }

    @PostMapping("/login")
    public UserView login(@Valid @RequestBody LoginRequest r, HttpSession session) {
        User u = users.findByEmail(r.email().toLowerCase()).orElseThrow(() -> new RuntimeException("Invalid email or password"));
        if (!encoder.matches(r.password(), u.getPasswordHash())) throw new RuntimeException("Invalid email or password");
        session.setAttribute("userId", u.getId());
        return UserView.of(u);
    }

    @GetMapping("/me")
    public UserView me(HttpSession session) {
        Object id = session.getAttribute("userId");
        if (id == null) throw new RuntimeException("Please log in first");
        User u = users.findById((Long) id).orElseThrow(() -> new RuntimeException("User not found"));
        return UserView.of(u);
    }

    @PostMapping("/logout")
    public Map<String, String> logout(HttpSession session) {
        session.invalidate();
        return Map.of("message", "Logged out");
    }
}
""")
add("src/main/java/tz/ac/atc/realestate/controller/PortalController.java", """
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
        // Values are copied into a domain object; the service checks property ownership.
        try {
            var c1 = VirtualTour.class.getDeclaredField("title"); c1.setAccessible(true); c1.set(v, r.title());
            var c2 = VirtualTour.class.getDeclaredField("description"); c2.setAccessible(true); c2.set(v, r.description());
            var c3 = VirtualTour.class.getDeclaredField("tourType"); c3.setAccessible(true); c3.set(v, r.tourType() == null ? TourType.VIDEO : r.tourType());
            var c4 = VirtualTour.class.getDeclaredField("tourUrl"); c4.setAccessible(true); c4.set(v, r.tourUrl());
        } catch (ReflectiveOperationException ex) { throw new RuntimeException("Could not create tour request"); }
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
""")
add("src/main/java/tz/ac/atc/realestate/controller/ApiExceptionHandler.java", """
package tz.ac.atc.realestate.controller;

import org.springframework.http.*;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestControllerAdvice
public class ApiExceptionHandler {
    @ExceptionHandler(RuntimeException.class)
    public ResponseEntity<Map<String,String>> handleRuntime(RuntimeException ex) {
        return ResponseEntity.badRequest().body(Map.of("error", ex.getMessage() == null ? "Request failed" : ex.getMessage()));
    }
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<Map<String,String>> handleValidation(MethodArgumentNotValidException ex) {
        String message = ex.getBindingResult().getFieldErrors().stream()
                .map(e -> e.getField() + ": " + e.getDefaultMessage()).findFirst().orElse("Invalid request");
        return ResponseEntity.badRequest().body(Map.of("error", message));
    }
}
""")
add("src/main/java/tz/ac/atc/realestate/config/DataInitializer.java", """
package tz.ac.atc.realestate.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.crypto.password.PasswordEncoder;
import tz.ac.atc.realestate.model.*;
import tz.ac.atc.realestate.repository.UserRepository;

@Configuration
public class DataInitializer {
    @Bean
    CommandLineRunner createDevelopmentAdmin(UserRepository users, PasswordEncoder encoder) {
        return args -> {
            if (!users.existsByEmail("admin@portal.local")) {
                users.save(new User("System Administrator", "admin@portal.local",
                        encoder.encode("Admin@12345"), "0000000000", UserRole.ADMIN));
            }
        };
    }
}
""")
add("src/main/resources/application.properties", """
spring.application.name=real-estate-portal
server.port=8080

# MySQL configuration (XAMPP)
spring.datasource.url=${DB_URL:jdbc:mysql://localhost:3306/real_estate_portal?createDatabaseIfNotExist=true&useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC}
spring.datasource.username=${DB_USERNAME:root}
spring.datasource.password=${DB_PASSWORD:}
spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver

spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=false
spring.jpa.properties.hibernate.format_sql=true
spring.jpa.open-in-view=false

server.servlet.session.cookie.http-only=true
server.servlet.session.cookie.same-site=lax

# For a local coursework demo only. Change credentials before deployment.
""")
add("src/main/resources/static/index.html", """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>EstateHub | Property Portal</title><link rel="stylesheet" href="/styles.css">
</head>
<body>
<header class="topbar"><a class="brand" href="/">Estate<span>Hub</span></a>
<nav><a href="#listings">Explore</a><a href="#how">How it works</a><button id="openAuth" class="outline">Login / Register</button></nav></header>
<section class="hero"><div><p class="eyebrow">FIND A PLACE TO CALL HOME</p><h1>Discover property.<br><em>Make your next move.</em></h1>
<p class="hero-copy">Explore homes, compare offers and preview properties through virtual tours.</p>
<a class="primary" href="#listings">Explore properties</a></div><div class="hero-card"><div class="hero-image"></div><p>Find your next chapter</p><small>Homes · Apartments · Land</small></div></section>
<main>
<section id="listings" class="section"><div class="section-head"><div><p class="eyebrow">PROPERTY MARKETPLACE</p><h2>Explore listings</h2></div>
<div class="filters"><input id="search" placeholder="Search location or title"><select id="type"><option value="">All property types</option><option>HOUSE</option><option>APARTMENT</option><option>LAND</option><option>COMMERCIAL</option></select><button id="searchBtn" class="primary">Search</button></div></div>
<div id="listingGrid" class="grid"><p>Loading listings…</p></div></section>
<section id="how" class="how"><p class="eyebrow">SIMPLE PROCESS</p><h2>From discovery to decision</h2><div class="steps"><article><b>01</b><h3>Explore</h3><p>Search properties by location, type and budget.</p></article><article><b>02</b><h3>Preview</h3><p>Review property details and available virtual tours.</p></article><article><b>03</b><h3>Make an offer</h3><p>Registered buyers can submit an offer to the seller.</p></article></div></section>
</main>
<footer>EstateHub · Academic demonstration project · 2026</footer>
<div id="authModal" class="modal hidden"><div class="modal-box"><button class="close" id="closeAuth">×</button><h2>Welcome to EstateHub</h2>
<div class="tabs"><button data-tab="login" class="active">Login</button><button data-tab="register">Register</button></div>
<form id="authForm"><div id="nameField" class="hidden"><label>Full name</label><input name="fullName"></div>
<label>Email</label><input name="email" type="email" required><label>Password</label><input name="password" type="password" required minlength="6">
<div id="roleField" class="hidden"><label>Account type</label><select name="role"><option>BUYER</option><option>SELLER</option></select></div>
<button class="primary full" type="submit">Continue</button></form><p id="authMessage" class="message"></p></div></div>
<script src="/app.js"></script></body></html>
""")
add("src/main/resources/static/styles.css", """
:root{--ink:#17251f;--muted:#66756e;--green:#1c6b4a;--lime:#d8efb4;--paper:#f7f8f4;--line:#e4e9e2}
*{box-sizing:border-box}body{margin:0;font-family:Inter,Arial,sans-serif;color:var(--ink);background:var(--paper)}a{color:inherit;text-decoration:none}
.topbar{height:76px;padding:0 7%;display:flex;align-items:center;justify-content:space-between;background:#fff;border-bottom:1px solid var(--line)}
.brand{font-size:25px;font-weight:800;letter-spacing:-1px}.brand span{color:var(--green)}nav{display:flex;align-items:center;gap:28px;color:#46554d;font-size:14px}
button,.primary{border:0;border-radius:8px;padding:12px 18px;cursor:pointer;font-weight:700}.primary{display:inline-block;background:var(--green);color:white}.outline{background:white;border:1px solid var(--green);color:var(--green)}
.hero{padding:75px 9%;display:grid;grid-template-columns:1.1fr .9fr;gap:7%;align-items:center;background:#edf3e9}.eyebrow{font-size:11px;font-weight:800;letter-spacing:2px;color:var(--green)}h1{font-size:clamp(42px,5vw,68px);line-height:1.04;letter-spacing:-3px;margin:16px 0}h1 em{font-family:Georgia,serif;font-weight:400;color:var(--green)}.hero-copy{max-width:470px;color:var(--muted);line-height:1.8;margin-bottom:28px}.hero-card{background:white;padding:12px;border-radius:16px;box-shadow:0 18px 45px #223c2917}.hero-image{height:260px;border-radius:10px;background:linear-gradient(0deg,#183b2c22,#183b2c00),url('https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=1000') center/cover}.hero-card p{font-weight:800;margin:14px 8px 4px}.hero-card small{color:var(--muted);margin:0 8px 10px;display:block}
.section{padding:75px 8%}.section-head{display:flex;justify-content:space-between;gap:25px;align-items:end;margin-bottom:30px}h2{font-size:36px;letter-spacing:-1.4px;margin:8px 0}.filters{display:flex;gap:8px;flex-wrap:wrap}.filters input,.filters select,input,select{padding:12px;border:1px solid var(--line);border-radius:7px;background:white;min-width:150px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.property-card{background:white;border:1px solid var(--line);border-radius:12px;overflow:hidden}.property-card img{width:100%;height:190px;object-fit:cover;background:#e6ebe4}.property-info{padding:17px}.property-info h3{margin:5px 0 8px}.muted{color:var(--muted);font-size:13px}.price{font-size:20px;font-weight:800;color:var(--green);margin:13px 0}.tag{display:inline-block;background:#edf5e8;color:var(--green);font-size:10px;font-weight:800;padding:6px 9px;border-radius:20px}
.how{background:#eaf1e7;padding:70px 9%;text-align:center}.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;text-align:left;margin-top:35px}.steps article{background:white;padding:25px;border-radius:12px}.steps b{color:var(--green);font-size:13px}.steps p{color:var(--muted);line-height:1.7}footer{text-align:center;padding:25px;color:var(--muted);font-size:12px}
.modal{position:fixed;inset:0;background:#14251dcc;display:grid;place-items:center;padding:20px}.hidden{display:none!important}.modal-box{width:min(430px,100%);background:white;border-radius:14px;padding:28px;position:relative}.close{position:absolute;right:15px;top:12px;background:none;font-size:25px}.tabs{display:flex;gap:10px;margin:20px 0}.tabs button{background:#edf2ed;flex:1}.tabs button.active{background:var(--green);color:white}form label{display:block;font-size:12px;font-weight:700;margin:12px 0 5px}form input,form select{width:100%}.full{width:100%;margin-top:20px}.message{font-size:13px;color:var(--green)}
@media(max-width:850px){.hero{grid-template-columns:1fr}.section-head{display:block}.filters{margin-top:20px}.grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){nav{gap:10px}.topbar{padding:0 4%}.grid,.steps{grid-template-columns:1fr}.hero{padding:55px 7%}.section{padding:55px 6%}h1{letter-spacing:-2px}}
""")
add("src/main/resources/static/app.js", """
const API = '/api';
let authTab = 'login';
const grid = document.querySelector('#listingGrid');
const money = n => new Intl.NumberFormat('en-TZ',{style:'currency',currency:'TZS',maximumFractionDigits:0}).format(n || 0);
async function request(url, options={}) {
  const response = await fetch(API + url, {credentials:'same-origin',headers:{'Content-Type':'application/json',...(options.headers||{})},...options});
  const data = response.status === 204 ? null : await response.json().catch(()=>({}));
  if (!response.ok) throw new Error(data.error || data.message || 'Request failed');
  return data;
}
function safe(value=''){return String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
async function loadListings(){
  grid.innerHTML='<p>Loading properties…</p>';
  try {
    const q = encodeURIComponent(document.querySelector('#search').value.trim());
    const type = encodeURIComponent(document.querySelector('#type').value);
    const properties = await request(`/properties/search?q=${q}&type=${type}`);
    if(!properties.length){grid.innerHTML='<p>No approved properties yet. Register as a seller and submit a listing.</p>';return;}
    grid.innerHTML=properties.map(p=>`<article class="property-card">
      <img src="${safe(p.coverImageUrl || 'https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800')}" alt="Property image">
      <div class="property-info"><span class="tag">${safe(p.propertyType)}</span><h3>${safe(p.title)}</h3>
      <p class="muted">⌖ ${safe(p.location)}</p><div class="price">${money(p.price)}</div>
      <p class="muted">${p.bedrooms||0} bedrooms · ${p.bathrooms||0} bathrooms</p>
      <button class="outline" onclick="viewProperty(${p.id})">View details</button></div></article>`).join('');
  } catch(e){grid.innerHTML=`<p>${safe(e.message)}. Make sure the application and database are running.</p>`;}
}
window.viewProperty = async id => {
  try {
    const p=await request(`/properties/${id}`);
    const tours=await request(`/properties/${id}/tours`);
    let extra=tours.length? '\\n\\nVirtual tours:\\n'+tours.map(t=>`${t.title} (${t.tourType}): ${t.tourUrl}`).join('\\n'):'\\n\\nNo virtual tour has been added yet.';
    alert(`${p.title}\\n${p.location}\\n${money(p.price)}\\n\\n${p.description}${extra}\\n\\nLog in as a buyer to place a bid or save a favorite.`);
  } catch(e){alert(e.message);}
};
document.querySelector('#searchBtn').addEventListener('click',loadListings);
document.querySelector('#openAuth').addEventListener('click',()=>document.querySelector('#authModal').classList.remove('hidden'));
document.querySelector('#closeAuth').addEventListener('click',()=>document.querySelector('#authModal').classList.add('hidden'));
document.querySelectorAll('[data-tab]').forEach(b=>b.addEventListener('click',()=>{
  authTab=b.dataset.tab;document.querySelectorAll('[data-tab]').forEach(x=>x.classList.toggle('active',x===b));
  document.querySelector('#nameField').classList.toggle('hidden',authTab!=='register');
  document.querySelector('#roleField').classList.toggle('hidden',authTab!=='register');
}));
document.querySelector('#authForm').addEventListener('submit',async e=>{
  e.preventDefault();const f=new FormData(e.target);const payload=Object.fromEntries(f.entries());
  try{
    const result=await request(authTab==='login'?'/auth/login':'/auth/register',{method:'POST',body:JSON.stringify(payload)});
    document.querySelector('#authMessage').textContent=authTab==='login'?`Welcome ${result.fullName}. Your session is active.`:'Account created. Please switch to Login.';
    if(authTab==='login')document.querySelector('#openAuth').textContent=result.fullName;
  }catch(err){document.querySelector('#authMessage').textContent=err.message;}
});
loadListings();
""")
add("database/create_database.sql", """
CREATE DATABASE IF NOT EXISTS real_estate_portal
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
""")
add("run.bat", r"""
@echo off
setlocal
cd /d "%~dp0"
title EstateHub - Real Estate Portal

echo ==============================================
echo   EstateHub - Real Estate Property Portal
echo ==============================================
echo.

where java >nul 2>nul
if errorlevel 1 (
  echo ERROR: Java was not found. Install a JDK (21 or newer) and configure PATH.
  pause
  exit /b 1
)

where mvn >nul 2>nul
if not errorlevel 1 (
  echo Starting with Maven...
  call mvn spring-boot:run
  goto end
)

echo Maven command was not found.
echo Checking common NetBeans Maven locations...
set "NB_MVN="
for %%P in ("%ProgramFiles%\NetBeans-*\netbeans\java\maven\bin\mvn.cmd" "%ProgramFiles%\NetBeans*\java\maven\bin\mvn.cmd" "%ProgramFiles%\NetBeans*\netbeans\java\maven\bin\mvn.cmd") do (
  if exist "%%~P" set "NB_MVN=%%~P"
)
if defined NB_MVN (
  echo Using %%NB_MVN%%
  call "%NB_MVN%" spring-boot:run
  goto end
)

echo.
echo Maven is required. Install Apache Maven or open this folder in NetBeans,
echo right-click the project and choose Run.
echo If you have not installed dependencies before, internet is required once.
pause
exit /b 1

:end
echo.
echo Application stopped.
pause
""")
add("README.md", """
# EstateHub — Real Estate Property Listing, Bidding, and Virtual Tour Portal

**Academic project | Java 21+ | Spring Boot 3.5 | Maven | MySQL | HTML/CSS/JavaScript**

EstateHub is a web-based academic demonstration portal where sellers submit property listings, buyers explore approved properties and place offers, and sellers respond to bids. A seller can attach a virtual-tour URL (video, 360 panorama or interactive 3D tour) and buyers can request a tour booking.

## 1. Features included

- Buyer and seller registration; login/logout using a server-side HTTP session.
- Admin account seeded automatically for local development.
- Seller property submission and editing.
- Admin listing moderation (approve/reject/activate).
- Public search by text, property type and price range (price range is supported by API).
- Buyers can place bids; sellers can accept or reject them.
- Virtual tour records with VIDEO, PANORAMIC_360 or INTERACTIVE_3D type and a URL.
- Buyer tour booking requests.
- Buyer favorites and notifications.
- Responsive HTML/CSS/JavaScript landing page.
- MySQL persistence through Spring Data JPA.

## 2. Technology

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript Fetch API |
| Backend | Java, Spring Boot REST |
| Persistence | Spring Data JPA / Hibernate |
| Database | MySQL (XAMPP) |
| Build | Maven |
| Password hashing | BCrypt |

## 3. Requirements

- JDK 21 or newer (project compiles with Java release 21).
- MySQL server. XAMPP is suitable.
- Maven 3.9+ (NetBeans may provide a bundled Maven).
- Internet access for the first Maven dependency download.

## 4. Run on Windows

1. Extract the ZIP to a normal folder, for example `C:\\JavaProjects\\real-estate-portal`.
2. Start **MySQL** in XAMPP. Apache is not required because Spring Boot serves the website.
3. The app uses MySQL `localhost:3306`, username `root`, and an empty password by default.
4. If your MySQL username/password differs, set environment variables before running:
   - `DB_USERNAME`
   - `DB_PASSWORD`
   - optionally `DB_URL`
5. Double-click `run.bat`. Alternatively open this folder in NetBeans as an existing Maven project and run it.
6. Wait for Spring Boot to finish starting, then open **http://localhost:8080**.

The database `real_estate_portal` is created automatically if the MySQL user has permission. You can also run `database/create_database.sql` in phpMyAdmin first.

## 5. Development admin account

For local coursework demonstration only:

- Email: `admin@portal.local`
- Password: `Admin@12345`

Change this password and remove/replace the development seed account before any real deployment. Do not expose this demo application to the public internet.

## 6. First-use workflow

1. Login as admin using the development account.
2. Register a separate account with role **SELLER**.
3. Register another account with role **BUYER**.
4. Seller submits a property using the API (sample below).
5. Admin approves its listing.
6. Buyer can find the property, place a bid and add it to favorites.
7. Seller can view incoming bids and accept/reject them.
8. Seller adds a virtual tour URL and buyer requests a booking.

The landing page includes listing search and registration/login. The remaining coursework operations are exposed through documented REST endpoints; this ZIP is a backend + starter frontend, not a finished commercial marketplace UI.

## 7. API overview

All endpoints are under `/api`. Login creates a session cookie; keep browser credentials enabled when calling the API.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register` | Create buyer/seller |
| POST | `/auth/login` | Login |
| GET | `/auth/me` | Current session user |
| POST | `/auth/logout` | Logout |
| GET | `/listings` | Public listings |
| GET | `/properties/search?q=&type=&min=&max=` | Search properties |
| GET | `/properties/{id}` | Property details |
| POST | `/properties` | Seller submits property |
| PUT | `/properties/{id}` | Owner/admin updates property |
| GET | `/my/properties` | Seller's properties |
| POST | `/listings/{id}/bids` | Buyer places bid |
| GET | `/my/bids` | Buyer's bids |
| GET | `/seller/bids` | Seller's received bids |
| POST | `/bids/{id}/accept` | Seller accepts bid |
| POST | `/bids/{id}/reject` | Seller rejects bid |
| POST | `/properties/{id}/tours` | Seller adds a tour |
| GET | `/properties/{id}/tours` | View tours for a property |
| POST | `/tours/{id}/bookings` | Buyer requests a tour booking |
| GET | `/my/bookings` | Buyer's bookings |
| POST | `/properties/{id}/favorites` | Add favorite |
| DELETE | `/properties/{id}/favorites` | Remove favorite |
| GET | `/my/favorites` | List favorites |
| GET | `/my/notifications` | List notifications |
| GET | `/admin/users` | Admin lists users |
| GET | `/admin/listings` | Admin lists all listings |
| POST | `/admin/listings/{id}/status` | Admin moderates listing |

### Example: register a seller

```json
{
  "fullName": "Amina Seller",
  "email": "amina@example.com",
  "password": "ChangeMe123!",
  "phone": "+255700000000",
  "role": "SELLER"
}
```

### Example: create a property (after seller login)

```json
{
  "title": "Three Bedroom House",
  "description": "A family house with parking and a garden.",
  "location": "Mbezi Beach, Dar es Salaam",
  "price": 150000000,
  "bedrooms": 3,
  "bathrooms": 2,
  "propertyType": "HOUSE",
  "coverImageUrl": "https://example.com/house.jpg"
}
```

The newly created listing begins with `PENDING`; admin must approve it before it appears in public search.

### Example: admin approves listing

```json
{
  "status": "ACTIVE"
}
```

Send this to `POST /api/admin/listings/{listingId}/status` while logged in as admin.

### Example: place a bid

```json
{
  "amount": 142000000
}
```

Send to `POST /api/listings/{listingId}/bids` while logged in as a buyer.

## 8. Class diagram and documentation

- `docs/PROJECT_GUIDE.md` — explanation of the whole system, layers, every main class, and a learning path.
- `docs/CLASS_DIAGRAM.md` — Mermaid UML class diagram.
- `docs/assets/class-diagram.svg` — diagram image that can be opened in a browser or inserted into a report.
- `docs/DEMO_VIDEO_SCRIPT.md` — storyboard and narration for recording a short project demonstration.

## 9. Important academic / production limitations

This is a functional academic starter implementation, not a production-ready property marketplace. Before real deployment, add stronger authorization policies, CSRF protection appropriate to the chosen frontend, rate limiting, audit logs, secure secret management, email verification/password reset, robust upload validation and storage, pagination, automated tests, and HTTPS.

- Virtual tours are represented by URLs. The app does not itself generate 360-degree imagery or host video files.
- Property images are currently represented by an image URL. A secure upload pipeline and cloud/local media storage are future enhancements.
- Bidding is an offer-and-response workflow, not a timed auction engine. There is no payment gateway or legal property transfer workflow.
- The starter frontend is intentionally small; seller/admin dashboards can be expanded as part of the coursework.

## 10. Troubleshooting

- **Cannot connect to MySQL:** start MySQL in XAMPP and check port 3306.
- **Access denied for user:** set `DB_USERNAME` and `DB_PASSWORD` to your local MySQL credentials.
- **Port 8080 is in use:** stop the other application or set `server.port=8081` in `application.properties`.
- **`mvn` is not recognized:** open the project in NetBeans as an existing Maven project, or install Maven and add its `bin` folder to PATH.
- **Maven dependency download fails:** check internet connection and retry.

"""
)
add("docs/PROJECT_GUIDE.md", """
# Project Guide — EstateHub

## 1. Project purpose

The Real Estate Property Listing, Bidding, and Virtual Tour Portal is a web application that connects property sellers with potential buyers. Sellers publish property information. Buyers search listings, preview tours and submit price offers. Sellers make decisions about offers. Administrators review listings and manage platform users.

The project is divided into three technical layers:

1. **Presentation layer:** HTML, CSS and JavaScript in `src/main/resources/static`.
2. **Application layer:** REST controllers and `PortalService` in Java.
3. **Data layer:** JPA entities and Spring Data repositories, stored in MySQL.

## 2. Main user roles

- **BUYER:** searches public properties, bids, books tours, saves favorites and reads notifications.
- **SELLER:** creates/updates their own properties, adds tour links and decides on bids received for their properties.
- **ADMIN:** reviews listings and can inspect users and listings.

A role is not just a label on the screen. The backend must check the role and ownership before allowing protected operations.

## 3. Explanation of every main model class

### User
Represents a registered person. `id` is the primary key; `fullName`, `email`, `phone` hold profile data; `passwordHash` stores a BCrypt hash rather than the original password; `role` determines whether the person is a buyer, seller or admin; `createdAt` records registration time.

### Property
Represents the physical asset being marketed. It stores title, description, location, asking price, bedroom/bathroom counts, property type, cover image URL and its seller. The `seller` field is a `@ManyToOne` relationship because one seller may own multiple properties.

### Listing
Represents the advertisement/publication state of a property. It has a one-to-one relationship to Property, a moderation status and a bidding-enabled flag. Separating Listing from Property allows the property data and its publication lifecycle to be treated separately.

### Bid
Represents one buyer's offer for one listing. It stores the offered amount, buyer, listing, status and creation time. Many Bid records may belong to one Listing. A seller can accept or reject a pending bid.

### VirtualTour
Represents a digital tour entry associated with a property. `tourType` describes whether its URL points to a video, panoramic 360 experience or interactive 3D tour. This project stores a URL; it does not create 360 media itself.

### TourBooking
Represents a buyer's request to view a VirtualTour at a preferred date and time. Its status starts as `PENDING`.

### Favorite
Connects a buyer to a property the buyer wants to revisit. A unique database constraint prevents the same buyer from saving the same property twice.

### Notification
Stores a message for a particular user, together with a read flag and timestamp. The current implementation creates notifications for important listing and bidding events.

## 4. Enum classes

Enums restrict a field to known values:
- `UserRole`: BUYER, SELLER, ADMIN.
- `PropertyType`: HOUSE, APARTMENT, LAND, COMMERCIAL.
- `ListingStatus`: PENDING, APPROVED, REJECTED, ACTIVE, SOLD, RENTED, CLOSED.
- `BidStatus`: PENDING, ACCEPTED, REJECTED, WITHDRAWN.
- `TourType`: VIDEO, PANORAMIC_360, INTERACTIVE_3D.

## 5. Controller, service and repository classes

### RealEstatePortalApplication
The Spring Boot entry point. The `main` method starts the embedded web server and Spring application context.

### AuthController
Handles registration, login, logout and current-session lookup. It uses `PasswordEncoder` to hash and verify passwords. The user ID is stored in the HTTP session after successful login.

### PortalController
Defines the REST API routes for properties, listings, bids, tours, bookings, favorites and admin operations. A controller receives HTTP requests, reads request data and delegates business work to the service.

### PortalService
Contains application/business rules: seller ownership checks, buyer-only bidding, admin-only moderation, bid decisions and notification creation. Keeping these rules in a service makes them reusable and easier to test.

### ApiExceptionHandler
Converts common application and validation errors into JSON responses instead of returning a raw Java stack trace to the browser.

### AppConfig
Creates a BCrypt `PasswordEncoder` bean. A Spring bean is an object managed by the Spring container and injected where needed.

### DataInitializer
Creates a development-only administrator account when the database does not already contain it. Do not use the sample password in a public deployment.

### Repository interfaces
Spring Data JPA generates common database operations from these interfaces:
- `UserRepository`
- `PropertyRepository`
- `ListingRepository`
- `BidRepository`
- `VirtualTourRepository`
- `TourBookingRepository`
- `FavoriteRepository`
- `NotificationRepository`

`JpaRepository<Entity, Long>` provides methods such as `save`, `findById`, `findAll` and `delete`. Method names such as `findByBuyerId` are interpreted by Spring Data to generate queries.

## 6. Important annotations

- `@Entity`: tells JPA that a class maps to a database table.
- `@Table`: customizes the table name and constraints.
- `@Id`: marks the primary key.
- `@GeneratedValue`: lets the database generate an ID.
- `@Column`: configures a database column.
- `@ManyToOne`: many records can reference one related record.
- `@OneToOne`: one record is paired with one other record.
- `@JoinColumn`: names the foreign-key column.
- `@Enumerated(EnumType.STRING)`: stores enum names as readable text.
- `@RestController`: class returns HTTP response data, commonly JSON.
- `@RequestMapping`: sets a common URL prefix.
- `@GetMapping`, `@PostMapping`, `@PutMapping`, `@DeleteMapping`: map HTTP methods to Java methods.
- `@RequestBody`: converts incoming JSON into a Java object.
- `@PathVariable`: reads a value from a URL path.
- `@RequestParam`: reads a query-string value.
- `@Service`: marks business-logic component.
- `@Transactional`: runs a method inside a database transaction.
- `@Bean`: registers an object in the Spring application context.
- `@Valid`: triggers validation rules on request data.

## 7. What happens when a buyer places a bid?

1. Browser sends `POST /api/listings/{id}/bids` with a JSON amount.
2. `PortalController.placeBid` receives the request.
3. The controller reads the logged-in user from the HTTP session.
4. `PortalService.placeBid` checks that the user is a buyer, the listing is active, the bid is positive and the buyer is not bidding on their own property.
5. `BidRepository` saves the Bid record.
6. `NotificationRepository` stores a notification for the seller.
7. Spring returns the saved bid as JSON.

## 8. Learning / presentation order

1. Open the model package and understand the entities.
2. Study enum types and relationships.
3. Study repository interfaces and `JpaRepository`.
4. Study `PortalService` business rules.
5. Study `AuthController` and `PortalController`.
6. Read `application.properties` to understand MySQL connection.
7. Open `static/index.html`, `styles.css` and `app.js`.
8. Run the project and test the API using the browser or Postman.

## 9. Suggested improvements

For a stronger final-year or advanced coursework submission, implement automated tests, pagination, robust role-based authorization, image/video upload with validation, password reset, email notifications, audit history, timed auction rules if required, and an actual interactive 360 viewer.
""")
add("docs/CLASS_DIAGRAM.md", """
# UML Class Diagram

The diagram below describes the main domain classes and their associations.

```mermaid
classDiagram
direction TB
class User {
  Long id
  String fullName
  String email
  String passwordHash
  String phone
  UserRole role
}
class Property {
  Long id
  String title
  String description
  String location
  double price
  int bedrooms
  int bathrooms
  PropertyType propertyType
  String coverImageUrl
}
class Listing {
  Long id
  ListingStatus status
  boolean biddingEnabled
}
class Bid {
  Long id
  double amount
  BidStatus status
  LocalDateTime createdAt
}
class VirtualTour {
  Long id
  String title
  String description
  TourType tourType
  String tourUrl
}
class TourBooking {
  Long id
  LocalDateTime preferredDateTime
  String status
}
class Favorite {
  Long id
}
class Notification {
  Long id
  String message
  boolean read
}
class UserRole {
  <<enumeration>>
  BUYER
  SELLER
  ADMIN
}
class PropertyType {
  <<enumeration>>
  HOUSE
  APARTMENT
  LAND
  COMMERCIAL
}
class ListingStatus {
  <<enumeration>>
  PENDING
  APPROVED
  REJECTED
  ACTIVE
  SOLD
  RENTED
  CLOSED
}
class BidStatus {
  <<enumeration>>
  PENDING
  ACCEPTED
  REJECTED
  WITHDRAWN
}
class TourType {
  <<enumeration>>
  VIDEO
  PANORAMIC_360
  INTERACTIVE_3D
}
User "1" --> "0..*" Property : seller owns
Property "1" --> "1" Listing : advertised as
Listing "1" --> "0..*" Bid : receives
User "1" --> "0..*" Bid : buyer places
Property "1" --> "0..*" VirtualTour : has
VirtualTour "1" --> "0..*" TourBooking : booked for
User "1" --> "0..*" TourBooking : requests
User "1" --> "0..*" Favorite : saves
Property "1" --> "0..*" Favorite : saved by
User "1" --> "0..*" Notification : receives
User --> UserRole
Property --> PropertyType
Listing --> ListingStatus
Bid --> BidStatus
VirtualTour --> TourType
```

## Relationship explanation

- One seller can own many properties; each property has one seller.
- Each property has one listing record in this implementation.
- One listing can receive many bids; each bid belongs to one buyer.
- One property can have multiple virtual tour records.
- A buyer can request multiple tour bookings.
- A buyer can favorite multiple properties; duplicate buyer/property favorites are prevented.
- A user can receive multiple notifications.
""")
add("docs/DEMO_VIDEO_SCRIPT.md", """
# Demo Video Script (record your own walkthrough)

This ZIP contains a storyboard and narration, not a pre-recorded MP4. Record your screen with a tool available on your computer (for example, Windows Snipping Tool screen recording or OBS Studio).

Suggested length: 3–5 minutes.

| Time | What to show | Suggested narration |
|---|---|---|
| 0:00–0:20 | Project title and homepage | “This is EstateHub, a Real Estate Property Listing, Bidding, and Virtual Tour Portal.” |
| 0:20–0:50 | Login/register | “The system supports buyers, sellers and administrators.” |
| 0:50–1:30 | Seller submits a property | “A seller provides the property title, description, location, price and property type.” |
| 1:30–2:00 | Admin listing moderation | “The administrator reviews pending property listings before they appear publicly.” |
| 2:00–2:40 | Buyer explores and bids | “A buyer searches for a property and can submit an offer.” |
| 2:40–3:15 | Seller responds to bid | “The seller can accept or reject a pending offer.” |
| 3:15–3:45 | Virtual tour and booking | “A property can have a video, 360-degree or interactive tour URL, and a buyer can request a booking.” |
| 3:45–4:15 | Database / class diagram | “The backend uses Spring Boot, JPA and MySQL, with separate classes for users, properties, listings, bids and tours.” |

Before recording, prepare:
- MySQL running in XAMPP.
- One seller account and one buyer account.
- At least one property, approved by admin.
- A valid sample video or 360 tour URL.
- A test bid and a booking.

Do not show real passwords, private data or personal accounts in the recording.
""")
add("docs/assets/class-diagram.svg", """\
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="850" viewBox="0 0 1200 850">
<rect width="1200" height="850" fill="#f7f8f4"/>
<text x="600" y="42" text-anchor="middle" font-family="Arial" font-size="27" font-weight="bold" fill="#17251f">EstateHub — Domain Class Diagram</text>
<defs><style>
.box{fill:#fff;stroke:#1c6b4a;stroke-width:2;rx:9}.head{fill:#1c6b4a}.ct{font: bold 17px Arial;fill:white}.tx{font:14px Arial;fill:#24352c}.rel{stroke:#64756b;stroke-width:2;fill:none}.rl{font:13px Arial;fill:#43574b}
</style></defs>
<!-- boxes -->
<g>
<rect class="box" x="40" y="100" width="245" height="185"/><rect class="head" x="40" y="100" width="245" height="38"/><text class="ct" x="162" y="125" text-anchor="middle">User</text>
<text class="tx" x="58" y="163">id: Long</text><text class="tx" x="58" y="185">fullName: String</text><text class="tx" x="58" y="207">email: String</text><text class="tx" x="58" y="229">passwordHash: String</text><text class="tx" x="58" y="251">role: UserRole</text><text class="tx" x="58" y="273">phone: String</text>
<rect class="box" x="385" y="90" width="270" height="220"/><rect class="head" x="385" y="90" width="270" height="38"/><text class="ct" x="520" y="115" text-anchor="middle">Property</text>
<text class="tx" x="403" y="153">id: Long</text><text class="tx" x="403" y="175">title: String</text><text class="tx" x="403" y="197">description: String</text><text class="tx" x="403" y="219">location: String</text><text class="tx" x="403" y="241">price: double</text><text class="tx" x="403" y="263">propertyType: PropertyType</text><text class="tx" x="403" y="285">seller: User</text>
<rect class="box" x="820" y="90" width="300" height="170"/><rect class="head" x="820" y="90" width="300" height="38"/><text class="ct" x="970" y="115" text-anchor="middle">Listing</text>
<text class="tx" x="840" y="155">id: Long</text><text class="tx" x="840" y="179">status: ListingStatus</text><text class="tx" x="840" y="203">biddingEnabled: boolean</text><text class="tx" x="840" y="227">property: Property</text>
<rect class="box" x="820" y="365" width="300" height="170"/><rect class="head" x="820" y="365" width="300" height="38"/><text class="ct" x="970" y="390" text-anchor="middle">Bid</text>
<text class="tx" x="840" y="430">id: Long</text><text class="tx" x="840" y="454">amount: double</text><text class="tx" x="840" y="478">status: BidStatus</text><text class="tx" x="840" y="502">buyer: User</text><text class="tx" x="840" y="524">listing: Listing</text>
<rect class="box" x="385" y="390" width="270" height="175"/><rect class="head" x="385" y="390" width="270" height="38"/><text class="ct" x="520" y="415" text-anchor="middle">VirtualTour</text>
<text class="tx" x="403" y="455">id: Long</text><text class="tx" x="403" y="479">title: String</text><text class="tx" x="403" y="503">tourType: TourType</text><text class="tx" x="403" y="527">tourUrl: String</text><text class="tx" x="403" y="551">property: Property</text>
<rect class="box" x="40" y="390" width="245" height="150"/><rect class="head" x="40" y="390" width="245" height="38"/><text class="ct" x="162" y="415" text-anchor="middle">TourBooking</text>
<text class="tx" x="58" y="455">id: Long</text><text class="tx" x="58" y="479">preferredDateTime</text><text class="tx" x="58" y="503">status: String</text><text class="tx" x="58" y="527">buyer: User</text>
<rect class="box" x="385" y="650" width="270" height="130"/><rect class="head" x="385" y="650" width="270" height="38"/><text class="ct" x="520" y="675" text-anchor="middle">Favorite</text><text class="tx" x="403" y="715">id: Long</text><text class="tx" x="403" y="739">buyer: User</text><text class="tx" x="403" y="763">property: Property</text>
<rect class="box" x="820" y="650" width="300" height="130"/><rect class="head" x="820" y="650" width="300" height="38"/><text class="ct" x="970" y="675" text-anchor="middle">Notification</text><text class="tx" x="840" y="715">id: Long</text><text class="tx" x="840" y="739">message: String</text><text class="tx" x="840" y="763">read: boolean</text>
</g>
<!-- relations -->
<path class="rel" d="M285 190 L385 190"/><text class="rl" x="300" y="178">seller 1 : many</text>
<path class="rel" d="M655 180 L820 180"/><text class="rl" x="690" y="168">1 : 1</text>
<path class="rel" d="M970 260 L970 365"/><text class="rl" x="982" y="320">1 : many</text>
<path class="rel" d="M655 475 L820 475"/><text class="rl" x="690" y="463">property tours</text>
<path class="rel" d="M285 465 L385 465"/><text class="rl" x="300" y="453">buyer booking</text>
<path class="rel" d="M520 310 L520 390"/>
<path class="rel" d="M162 285 L162 390"/>
<path class="rel" d="M520 565 L520 650"/>
<path class="rel" d="M970 535 L970 650"/>
<text x="600" y="820" text-anchor="middle" font-family="Arial" font-size="13" fill="#66756e">Simplified conceptual diagram — see CLASS_DIAGRAM.md for full UML relationships.</text>
</svg>
""")
add("src/main/resources/static/.keep", "")
add("uploads/.gitkeep", "")

# Write all project files
for rel, content in files.items():
    p = base / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

# Create zip
zip_path = Path("/mnt/data/Real_Estate_Property_Portal.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for p in base.rglob("*"):
        if p.is_file():
            z.write(p, p.relative_to(base.parent))

print(f"Created {zip_path} with {sum(1 for p in base.rglob('*') if p.is_file())} files.")
print("Project source, README, detailed guide, Mermaid class diagram, SVG diagram, SQL, frontend, and run.bat are included.")
