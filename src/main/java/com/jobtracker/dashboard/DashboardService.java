package com.jobtracker.dashboard;

import java.time.LocalDateTime;
import java.util.List;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.jobtracker.application.JobApplicationRepository;
import com.jobtracker.dashboard.dto.DashboardSummaryResponse;
import com.jobtracker.dashboard.dto.UpcomingInterviewResponse;
import com.jobtracker.interview.InterviewRepository;
import com.jobtracker.security.SecurityUtils;

@Service
public class DashboardService {

    private final JobApplicationRepository applicationRepository;
    private final InterviewRepository interviewRepository;

    public DashboardService(
            JobApplicationRepository applicationRepository,
            InterviewRepository interviewRepository
    ) {
        this.applicationRepository = applicationRepository;
        this.interviewRepository = interviewRepository;
    }

    @Transactional(readOnly = true)
    public DashboardSummaryResponse summary() {
        Long userId = SecurityUtils.currentUserId();
        DashboardSummaryResponse response = new DashboardSummaryResponse();

        long total = 0;
        for (JobApplicationRepository.StatusCount row : applicationRepository.countByStatusForUser(userId)) {
            response.getByStatus().put(row.getStatus().name(), row.getTotal());
            total += row.getTotal();
        }
        response.setTotalApplications(total);

        List<UpcomingInterviewResponse> upcoming = interviewRepository
                .findUpcomingForUser(userId, LocalDateTime.now())
                .stream()
                .limit(5)
                .map(UpcomingInterviewResponse::from)
                .toList();
        response.setUpcomingInterviews(upcoming);

        return response;
    }
}
