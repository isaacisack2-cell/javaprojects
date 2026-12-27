package com.isaac.apartmentsecurity.service;

import java.util.Map;

import org.springframework.stereotype.Service;

import com.isaac.apartmentsecurity.dto.VisitorRequest;

@Service
public class VisitorService {
    public Map<String, String> registerVisitor(VisitorRequest request) {
        return Map.of(
            "message","Visitor's informations received",
            "fullName",request.fullName(),
            "phoneNumber",request.phoneNumber(),
            "apartmentNumber", request.apartmentNumber(),
            "visitPurpose", request.visitPurpose()
        );
    }
}