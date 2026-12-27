package com.isaac.apartmentsecurity.controller;

import java.util.Map;

import com.isaac.apartmentsecurity.dto.VisitorRequest;
import com.isaac.apartmentsecurity.service.VisitorService;

import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

@RestController
public class VisitorController {
    private final VisitorService visitorService;

    public VisitorController(VisitorService visitorService) {
        this.visitorService = visitorService;
    }

    @PostMapping("/api/visitors")
    public Map<String, String> registerVisitor(@Valid @RequestBody VisitorRequest request) {
        return visitorService.registerVisitor(request);
    }

    @PostMapping("/test")
    public String testing() {
        return "testing ok";
    }u
}