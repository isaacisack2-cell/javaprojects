package tz.ac.atc.realestate.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tz.ac.atc.realestate.model.*;
import java.util.*;

public interface VirtualTourRepository extends JpaRepository<VirtualTour, Long> {
    List<VirtualTour> findByPropertyId(Long propertyId);
}
