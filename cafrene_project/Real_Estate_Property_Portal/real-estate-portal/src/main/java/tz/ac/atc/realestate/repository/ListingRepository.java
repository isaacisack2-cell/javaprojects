package tz.ac.atc.realestate.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tz.ac.atc.realestate.model.*;
import java.util.*;

public interface ListingRepository extends JpaRepository<Listing, Long> {
    Optional<Listing> findByPropertyId(Long propertyId); List<Listing> findByStatus(ListingStatus status);
}
