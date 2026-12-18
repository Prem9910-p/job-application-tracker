package com.jobtracker.interview;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

public interface InterviewRepository extends JpaRepository<Interview, Long> {

    List<Interview> findByApplicationIdOrderByInterviewAtAsc(Long applicationId);

    Optional<Interview> findByIdAndApplicationUserId(Long id, Long userId);

    @Query("""
            SELECT i FROM Interview i
            WHERE i.application.user.id = :userId
              AND i.interviewAt >= :from
            ORDER BY i.interviewAt ASC
            """)
    List<Interview> findUpcomingForUser(@Param("userId") Long userId, @Param("from") LocalDateTime from);
}
