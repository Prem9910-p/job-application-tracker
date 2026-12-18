package com.jobtracker.application;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.jobtracker.application.dto.ApplicationRequest;
import com.jobtracker.application.dto.ApplicationResponse;
import com.jobtracker.application.dto.PageResponse;
import com.jobtracker.common.ApiException;
import com.jobtracker.security.SecurityUtils;
import com.jobtracker.user.User;
import com.jobtracker.user.UserRepository;

@Service
public class JobApplicationService {

    private final JobApplicationRepository applicationRepository;
    private final UserRepository userRepository;

    public JobApplicationService(
            JobApplicationRepository applicationRepository,
            UserRepository userRepository
    ) {
        this.applicationRepository = applicationRepository;
        this.userRepository = userRepository;
    }

    @Transactional
    public ApplicationResponse create(ApplicationRequest request) {
        Long userId = SecurityUtils.currentUserId();
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new ApiException(HttpStatus.UNAUTHORIZED, "User not found"));

        JobApplication application = new JobApplication();
        application.setUser(user);
        applyRequest(application, request);
        return ApplicationResponse.from(applicationRepository.save(application));
    }

    @Transactional(readOnly = true)
    public ApplicationResponse getById(Long id) {
        return ApplicationResponse.from(getOwnedApplication(id));
    }

    @Transactional(readOnly = true)
    public PageResponse<ApplicationResponse> search(
            ApplicationStatus status,
            String company,
            String q,
            Pageable pageable
    ) {
        Long userId = SecurityUtils.currentUserId();
        String normalizedCompany = blankToNull(company);
        String normalizedQuery = blankToNull(q);

        Page<ApplicationResponse> page = applicationRepository
                .search(userId, status, normalizedCompany, normalizedQuery, pageable)
                .map(ApplicationResponse::from);

        return PageResponse.from(page);
    }

    @Transactional
    public ApplicationResponse update(Long id, ApplicationRequest request) {
        JobApplication application = getOwnedApplication(id);
        applyRequest(application, request);
        return ApplicationResponse.from(applicationRepository.save(application));
    }

    @Transactional
    public ApplicationResponse updateStatus(Long id, ApplicationStatus status) {
        JobApplication application = getOwnedApplication(id);
        application.setStatus(status);
        return ApplicationResponse.from(applicationRepository.save(application));
    }

    @Transactional
    public void delete(Long id) {
        JobApplication application = getOwnedApplication(id);
        applicationRepository.delete(application);
    }

    public JobApplication getOwnedApplication(Long id) {
        Long userId = SecurityUtils.currentUserId();
        return applicationRepository.findByIdAndUserId(id, userId)
                .orElseThrow(() -> new ApiException(HttpStatus.NOT_FOUND, "Application not found"));
    }

    private void applyRequest(JobApplication application, ApplicationRequest request) {
        application.setCompany(request.getCompany().trim());
        application.setRoleTitle(request.getRoleTitle().trim());
        application.setJobUrl(blankToNull(request.getJobUrl()));
        application.setLocation(blankToNull(request.getLocation()));
        application.setSalaryRange(blankToNull(request.getSalaryRange()));
        application.setStatus(request.getStatus());
        application.setAppliedOn(request.getAppliedOn());
    }

    private String blankToNull(String value) {
        if (value == null || value.isBlank()) {
            return null;
        }
        return value.trim();
    }
}
