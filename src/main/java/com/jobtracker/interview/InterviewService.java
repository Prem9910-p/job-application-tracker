package com.jobtracker.interview;

import java.util.List;

import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.jobtracker.application.JobApplication;
import com.jobtracker.application.JobApplicationService;
import com.jobtracker.common.ApiException;
import com.jobtracker.interview.dto.InterviewRequest;
import com.jobtracker.interview.dto.InterviewResponse;
import com.jobtracker.security.SecurityUtils;

@Service
public class InterviewService {

    private final InterviewRepository interviewRepository;
    private final JobApplicationService applicationService;

    public InterviewService(InterviewRepository interviewRepository, JobApplicationService applicationService) {
        this.interviewRepository = interviewRepository;
        this.applicationService = applicationService;
    }

    @Transactional(readOnly = true)
    public List<InterviewResponse> listForApplication(Long applicationId) {
        applicationService.getOwnedApplication(applicationId);
        return interviewRepository.findByApplicationIdOrderByInterviewAtAsc(applicationId)
                .stream()
                .map(InterviewResponse::from)
                .toList();
    }

    @Transactional
    public InterviewResponse create(Long applicationId, InterviewRequest request) {
        JobApplication application = applicationService.getOwnedApplication(applicationId);
        Interview interview = new Interview();
        interview.setApplication(application);
        applyRequest(interview, request);
        return InterviewResponse.from(interviewRepository.save(interview));
    }

    @Transactional
    public InterviewResponse update(Long interviewId, InterviewRequest request) {
        Interview interview = getOwnedInterview(interviewId);
        applyRequest(interview, request);
        return InterviewResponse.from(interviewRepository.save(interview));
    }

    @Transactional
    public void delete(Long interviewId) {
        Interview interview = getOwnedInterview(interviewId);
        interviewRepository.delete(interview);
    }

    private Interview getOwnedInterview(Long interviewId) {
        Long userId = SecurityUtils.currentUserId();
        return interviewRepository.findByIdAndApplicationUserId(interviewId, userId)
                .orElseThrow(() -> new ApiException(HttpStatus.NOT_FOUND, "Interview not found"));
    }

    private void applyRequest(Interview interview, InterviewRequest request) {
        interview.setInterviewAt(request.getInterviewAt());
        interview.setType(request.getType());
        interview.setMeetingLink(blankToNull(request.getMeetingLink()));
        interview.setResult(request.getResult());
        interview.setNotes(blankToNull(request.getNotes()));
    }

    private String blankToNull(String value) {
        if (value == null || value.isBlank()) {
            return null;
        }
        return value.trim();
    }
}
