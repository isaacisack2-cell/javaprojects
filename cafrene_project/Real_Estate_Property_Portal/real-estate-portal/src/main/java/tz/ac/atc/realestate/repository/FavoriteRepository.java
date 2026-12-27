package tz.ac.atc.realestate.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tz.ac.atc.realestate.model.*;
import java.util.*;

public interface FavoriteRepository extends JpaRepository<Favorite, Long> {
    boolean existsByBuyerIdAndPropertyId(Long buyerId, Long propertyId); List<Favorite> findByBuyerId(Long buyerId); Optional<Favorite> findByBuyerIdAndPropertyId(Long buyerId, Long propertyId);
}
