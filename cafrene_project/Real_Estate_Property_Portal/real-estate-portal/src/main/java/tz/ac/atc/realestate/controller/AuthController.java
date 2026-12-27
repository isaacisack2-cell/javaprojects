package tz.ac.atc.realestate.controller;

import jakarta.servlet.http.HttpSession;
import jakarta.validation.Valid;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;
import tz.ac.atc.realestate.model.*;
import tz.ac.atc.realestate.repository.UserRepository;
import java.util.Map;

@RestController
@RequestMapping("/api/auth")
public class AuthController {
    private final UserRepository users;
    private final PasswordEncoder encoder;
    public AuthController(UserRepository users, PasswordEncoder encoder) { this.users = users; this.encoder = encoder; }

    public record RegisterRequest(@NotBlank String fullName, @Email @NotBlank String email,
                                  @NotBlank String password, String phone, UserRole role) {}
    public record LoginRequest(@Email @NotBlank String email, @NotBlank String password) {}
    public record UserView(Long id, String fullName, String email, String phone, UserRole role) {
        static UserView of(User u) { return new UserView(u.getId(), u.getFullName(), u.getEmail(), u.getPhone(), u.getRole()); }
    }

    @PostMapping("/register")
    public UserView register(@Valid @RequestBody RegisterRequest r) {
        if (users.existsByEmail(r.email().toLowerCase())) throw new RuntimeException("Email is already registered");
        UserRole role = r.role() == null ? UserRole.BUYER : r.role();
        if (role == UserRole.ADMIN) throw new RuntimeException("Admin accounts are created by the system administrator");
        User u = new User(r.fullName(), r.email().toLowerCase(), encoder.encode(r.password()), r.phone(), role);
        return UserView.of(users.save(u));
    }

    @PostMapping("/login")
    public UserView login(@Valid @RequestBody LoginRequest r, HttpSession session) {
        User u = users.findByEmail(r.email().toLowerCase()).orElseThrow(() -> new RuntimeException("Invalid email or password"));
        if (!encoder.matches(r.password(), u.getPasswordHash())) throw new RuntimeException("Invalid email or password");
        session.setAttribute("userId", u.getId());
        return UserView.of(u);
    }

    @GetMapping("/me")
    public UserView me(HttpSession session) {
        Object id = session.getAttribute("userId");
        if (id == null) throw new RuntimeException("Please log in first");
        User u = users.findById((Long) id).orElseThrow(() -> new RuntimeException("User not found"));
        return UserView.of(u);
    }

    @PostMapping("/logout")
    public Map<String, String> logout(HttpSession session) {
        session.invalidate();
        return Map.of("message", "Logged out");
    }
}
