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
