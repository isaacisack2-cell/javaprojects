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
