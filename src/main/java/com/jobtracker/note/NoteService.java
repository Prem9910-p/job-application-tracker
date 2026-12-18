package com.jobtracker.note;

import java.util.List;

import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.jobtracker.application.JobApplication;
import com.jobtracker.application.JobApplicationService;
import com.jobtracker.common.ApiException;
import com.jobtracker.note.dto.NoteRequest;
import com.jobtracker.note.dto.NoteResponse;
import com.jobtracker.security.SecurityUtils;

@Service
public class NoteService {

    private final NoteRepository noteRepository;
    private final JobApplicationService applicationService;

    public NoteService(NoteRepository noteRepository, JobApplicationService applicationService) {
        this.noteRepository = noteRepository;
        this.applicationService = applicationService;
    }

    @Transactional(readOnly = true)
    public List<NoteResponse> listForApplication(Long applicationId) {
        applicationService.getOwnedApplication(applicationId);
        return noteRepository.findByApplicationIdOrderByCreatedAtDesc(applicationId)
                .stream()
                .map(NoteResponse::from)
                .toList();
    }

    @Transactional
    public NoteResponse create(Long applicationId, NoteRequest request) {
        JobApplication application = applicationService.getOwnedApplication(applicationId);
        Note note = new Note();
        note.setApplication(application);
        note.setContent(request.getContent().trim());
        return NoteResponse.from(noteRepository.save(note));
    }

    @Transactional
    public void delete(Long noteId) {
        Long userId = SecurityUtils.currentUserId();
        Note note = noteRepository.findByIdAndApplicationUserId(noteId, userId)
                .orElseThrow(() -> new ApiException(HttpStatus.NOT_FOUND, "Note not found"));
        noteRepository.delete(note);
    }
}
