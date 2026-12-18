package com.jobtracker.dashboard.dto;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import com.jobtracker.application.ApplicationStatus;

public class DashboardSummaryResponse {

    private long totalApplications;
    private Map<String, Long> byStatus = new LinkedHashMap<>();
    private List<UpcomingInterviewResponse> upcomingInterviews;

    public DashboardSummaryResponse() {
        for (ApplicationStatus status : ApplicationStatus.values()) {
            byStatus.put(status.name(), 0L);
        }
    }

    public long getTotalApplications() {
        return totalApplications;
    }

    public void setTotalApplications(long totalApplications) {
        this.totalApplications = totalApplications;
    }

    public Map<String, Long> getByStatus() {
        return byStatus;
    }

    public void setByStatus(Map<String, Long> byStatus) {
        this.byStatus = byStatus;
    }

    public List<UpcomingInterviewResponse> getUpcomingInterviews() {
        return upcomingInterviews;
    }

    public void setUpcomingInterviews(List<UpcomingInterviewResponse> upcomingInterviews) {
        this.upcomingInterviews = upcomingInterviews;
    }
}
