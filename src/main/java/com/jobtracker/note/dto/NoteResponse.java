package com.jobtracker.note.dto;

import java.time.Instant;

import com.jobtracker.note.Note;

public class NoteResponse {

    private Long id;
    private Long applicationId;
    private String content;
    private Instant createdAt;

    public static NoteResponse from(Note note) {
        NoteResponse response = new NoteResponse();
        response.id = note.getId();
        response.applicationId = note.getApplication().getId();
        response.content = note.getContent();
        response.createdAt = note.getCreatedAt();
        return response;
    }

    public Long getId() {
        return id;
    }

    public Long getApplicationId() {
        return applicationId;
    }

    public String getContent() {
        return content;
    }

    public Instant getCreatedAt() {
        return createdAt;
    }
}
