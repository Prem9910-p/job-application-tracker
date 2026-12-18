package com.jobtracker.dashboard.dto;

import java.time.LocalDateTime;

import com.jobtracker.interview.Interview;
import com.jobtracker.interview.InterviewType;

public class UpcomingInterviewResponse {

    private Long applicationId;
    private String company;
    private LocalDateTime interviewAt;
    private InterviewType type;

    public static UpcomingInterviewResponse from(Interview interview) {
        UpcomingInterviewResponse response = new UpcomingInterviewResponse();
        response.applicationId = interview.getApplication().getId();
        response.company = interview.getApplication().getCompany();
        response.interviewAt = interview.getInterviewAt();
        response.type = interview.getType();
        return response;
    }

    public Long getApplicationId() {
        return applicationId;
    }

    public String getCompany() {
        return company;
    }

    public LocalDateTime getInterviewAt() {
        return interviewAt;
    }

    public InterviewType getType() {
        return type;
    }
}
