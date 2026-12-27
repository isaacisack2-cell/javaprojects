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
