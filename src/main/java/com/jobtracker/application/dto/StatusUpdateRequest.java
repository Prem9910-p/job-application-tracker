package com.jobtracker.application.dto;

import com.jobtracker.application.ApplicationStatus;

import jakarta.validation.constraints.NotNull;

public class StatusUpdateRequest {

    @NotNull
    private ApplicationStatus status;

    public ApplicationStatus getStatus() {
        return status;
    }

    public void setStatus(ApplicationStatus status) {
        this.status = status;
    }
}
