package tz.ac.atc.realestate.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tz.ac.atc.realestate.model.*;
import java.util.*;

public interface TourBookingRepository extends JpaRepository<TourBooking, Long> {
    List<TourBooking> findByBuyerId(Long buyerId);
}
