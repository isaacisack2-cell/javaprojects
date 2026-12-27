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
