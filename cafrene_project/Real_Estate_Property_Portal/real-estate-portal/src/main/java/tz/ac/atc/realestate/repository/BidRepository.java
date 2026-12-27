package tz.ac.atc.realestate.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tz.ac.atc.realestate.model.*;
import java.util.*;

public interface BidRepository extends JpaRepository<Bid, Long> {
    List<Bid> findByListingId(Long listingId); List<Bid> findByBuyerId(Long buyerId);
}
