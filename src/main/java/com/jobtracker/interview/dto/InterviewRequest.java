package com.jobtracker.interview.dto;

import java.time.LocalDateTime;

import com.jobtracker.interview.InterviewResult;
import com.jobtracker.interview.InterviewType;

import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

public class InterviewRequest {

    @NotNull
    private LocalDateTime interviewAt;

    @NotNull
    private InterviewType type;

    @Size(max = 500)
    private String meetingLink;

    @NotNull
    private InterviewResult result;

    private String notes;

    public LocalDateTime getInterviewAt() {
        return interviewAt;
    }

    public void setInterviewAt(LocalDateTime interviewAt) {
        this.interviewAt = interviewAt;
    }

    public InterviewType getType() {
        return type;
    }

    public void setType(InterviewType type) {
        this.type = type;
    }

    public String getMeetingLink() {
        return meetingLink;
    }

    public void setMeetingLink(String meetingLink) {
        this.meetingLink = meetingLink;
    }

    public InterviewResult getResult() {
        return result;
    }

    public void setResult(InterviewResult result) {
        this.result = result;
    }

    public String getNotes() {
        return notes;
    }

    public void setNotes(String notes) {
        this.notes = notes;
    }
}
