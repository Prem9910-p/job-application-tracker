package com.jobtracker.interview.dto;

import java.time.Instant;
import java.time.LocalDateTime;

import com.jobtracker.interview.Interview;
import com.jobtracker.interview.InterviewResult;
import com.jobtracker.interview.InterviewType;

public class InterviewResponse {

    private Long id;
    private Long applicationId;
    private LocalDateTime interviewAt;
    private InterviewType type;
    private String meetingLink;
    private InterviewResult result;
    private String notes;
    private Instant createdAt;
    private String company;

    public static InterviewResponse from(Interview interview) {
        InterviewResponse response = new InterviewResponse();
        response.id = interview.getId();
        response.applicationId = interview.getApplication().getId();
        response.interviewAt = interview.getInterviewAt();
        response.type = interview.getType();
        response.meetingLink = interview.getMeetingLink();
        response.result = interview.getResult();
        response.notes = interview.getNotes();
        response.createdAt = interview.getCreatedAt();
        response.company = interview.getApplication().getCompany();
        return response;
    }

    public Long getId() {
        return id;
    }

    public Long getApplicationId() {
        return applicationId;
    }

    public LocalDateTime getInterviewAt() {
        return interviewAt;
    }

    public InterviewType getType() {
        return type;
    }

    public String getMeetingLink() {
        return meetingLink;
    }

    public InterviewResult getResult() {
        return result;
    }

    public String getNotes() {
        return notes;
    }

    public Instant getCreatedAt() {
        return createdAt;
    }

    public String getCompany() {
        return company;
    }
}
