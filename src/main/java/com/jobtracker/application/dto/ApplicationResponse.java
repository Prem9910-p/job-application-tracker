package com.jobtracker.application.dto;

import java.time.Instant;
import java.time.LocalDate;

import com.jobtracker.application.ApplicationStatus;
import com.jobtracker.application.JobApplication;

public class ApplicationResponse {

    private Long id;
    private String company;
    private String roleTitle;
    private String jobUrl;
    private String location;
    private String salaryRange;
    private ApplicationStatus status;
    private LocalDate appliedOn;
    private Instant createdAt;
    private Instant updatedAt;

    public static ApplicationResponse from(JobApplication application) {
        ApplicationResponse response = new ApplicationResponse();
        response.id = application.getId();
        response.company = application.getCompany();
        response.roleTitle = application.getRoleTitle();
        response.jobUrl = application.getJobUrl();
        response.location = application.getLocation();
        response.salaryRange = application.getSalaryRange();
        response.status = application.getStatus();
        response.appliedOn = application.getAppliedOn();
        response.createdAt = application.getCreatedAt();
        response.updatedAt = application.getUpdatedAt();
        return response;
    }

    public Long getId() {
        return id;
    }

    public String getCompany() {
        return company;
    }

    public String getRoleTitle() {
        return roleTitle;
    }

    public String getJobUrl() {
        return jobUrl;
    }

    public String getLocation() {
        return location;
    }

    public String getSalaryRange() {
        return salaryRange;
    }

    public ApplicationStatus getStatus() {
        return status;
    }

    public LocalDate getAppliedOn() {
        return appliedOn;
    }

    public Instant getCreatedAt() {
        return createdAt;
    }

    public Instant getUpdatedAt() {
        return updatedAt;
    }
}
