package com.jobtracker.note;

import java.util.List;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

import com.jobtracker.note.dto.NoteRequest;
import com.jobtracker.note.dto.NoteResponse;

import jakarta.validation.Valid;

@RestController
public class NoteController {

    private final NoteService noteService;

    public NoteController(NoteService noteService) {
        this.noteService = noteService;
    }

    @GetMapping("/api/applications/{applicationId}/notes")
    public ResponseEntity<List<NoteResponse>> list(@PathVariable Long applicationId) {
        return ResponseEntity.ok(noteService.listForApplication(applicationId));
    }

    @PostMapping("/api/applications/{applicationId}/notes")
    public ResponseEntity<NoteResponse> create(
            @PathVariable Long applicationId,
            @Valid @RequestBody NoteRequest request
    ) {
        return ResponseEntity.status(HttpStatus.CREATED).body(noteService.create(applicationId, request));
    }

    @DeleteMapping("/api/notes/{noteId}")
    public ResponseEntity<Void> delete(@PathVariable Long noteId) {
        noteService.delete(noteId);
        return ResponseEntity.noContent().build();
    }
}
