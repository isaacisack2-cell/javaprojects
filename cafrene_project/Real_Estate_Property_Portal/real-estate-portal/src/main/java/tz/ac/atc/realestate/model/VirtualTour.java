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
