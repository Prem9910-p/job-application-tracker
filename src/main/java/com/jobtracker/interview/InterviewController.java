package com.jobtracker.interview;

import java.util.List;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

import com.jobtracker.interview.dto.InterviewRequest;
import com.jobtracker.interview.dto.InterviewResponse;

import jakarta.validation.Valid;

@RestController
public class InterviewController {

    private final InterviewService interviewService;

    public InterviewController(InterviewService interviewService) {
        this.interviewService = interviewService;
    }

    @GetMapping("/api/applications/{applicationId}/interviews")
    public ResponseEntity<List<InterviewResponse>> list(@PathVariable Long applicationId) {
        return ResponseEntity.ok(interviewService.listForApplication(applicationId));
    }

    @PostMapping("/api/applications/{applicationId}/interviews")
    public ResponseEntity<InterviewResponse> create(
            @PathVariable Long applicationId,
            @Valid @RequestBody InterviewRequest request
    ) {
        return ResponseEntity.status(HttpStatus.CREATED).body(interviewService.create(applicationId, request));
    }

    @PutMapping("/api/interviews/{interviewId}")
    public ResponseEntity<InterviewResponse> update(
            @PathVariable Long interviewId,
            @Valid @RequestBody InterviewRequest request
    ) {
        return ResponseEntity.ok(interviewService.update(interviewId, request));
    }

    @DeleteMapping("/api/interviews/{interviewId}")
    public ResponseEntity<Void> delete(@PathVariable Long interviewId) {
        interviewService.delete(interviewId);
        return ResponseEntity.noContent().build();
    }
}
