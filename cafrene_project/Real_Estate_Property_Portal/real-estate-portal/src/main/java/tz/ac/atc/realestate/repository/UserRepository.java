package tz.ac.atc.realestate.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import tz.ac.atc.realestate.model.*;
import java.util.*;

public interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByEmail(String email); boolean existsByEmail(String email);
}
