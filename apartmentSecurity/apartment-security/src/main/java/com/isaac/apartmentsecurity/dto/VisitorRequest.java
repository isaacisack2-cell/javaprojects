package com.isaac.apartmentsecurity.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

public record VisitorRequest(
    @NotBlank(message = "Full Name is required")
    @Size(min = 3, max = 100, message = "Full Name must contain between 3 and 100 characters")
    String fullName,

    @NotBlank(message = "Phone Number is required")
    @Pattern(regexp = "^[0-9]{10}", message = "Phone Number must contain exactly 10 digits")
    String phoneNumber,

    @NotBlank(message = "Apartment Number is required")
    @Size(max = 20, message = "Apartment Number cannot exceed 20 characters")
    String apartmentNumber,

    @NotBlank(message = "Visit Purpose is required")
    @Size(min = 3, max = 255, message = "Visit Purpose must contain between 3 and 255 characters")
    String visitPurpose
) {
}