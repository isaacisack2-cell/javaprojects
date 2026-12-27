package tz.ac.atc.realestate.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.crypto.password.PasswordEncoder;
import tz.ac.atc.realestate.model.*;
import tz.ac.atc.realestate.repository.UserRepository;

@Configuration
public class DataInitializer {
    @Bean
    CommandLineRunner createDevelopmentAdmin(UserRepository users, PasswordEncoder encoder) {
        return args -> {
            if (!users.existsByEmail("admin@portal.local")) {
                users.save(new User("System Administrator", "admin@portal.local",
                        encoder.encode("Admin@12345"), "0000000000", UserRole.ADMIN));
            }
        };
    }
}
