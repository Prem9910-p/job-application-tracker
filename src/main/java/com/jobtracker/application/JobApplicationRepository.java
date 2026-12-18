package com.jobtracker.application;

import java.util.List;
import java.util.Optional;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

public interface JobApplicationRepository extends JpaRepository<JobApplication, Long> {

    Optional<JobApplication> findByIdAndUserId(Long id, Long userId);

    boolean existsByIdAndUserId(Long id, Long userId);

    @Query("""
            SELECT a FROM JobApplication a
            WHERE a.user.id = :userId
              AND (:status IS NULL OR a.status = :status)
              AND (:company IS NULL OR LOWER(a.company) LIKE LOWER(CONCAT('%', :company, '%')))
              AND (
                    :q IS NULL OR :q = '' OR
                    LOWER(a.company) LIKE LOWER(CONCAT('%', :q, '%')) OR
                    LOWER(a.roleTitle) LIKE LOWER(CONCAT('%', :q, '%'))
                  )
            """)
    Page<JobApplication> search(
            @Param("userId") Long userId,
            @Param("status") ApplicationStatus status,
            @Param("company") String company,
            @Param("q") String q,
            Pageable pageable
    );

    @Query("""
            SELECT a.status AS status, COUNT(a) AS total
            FROM JobApplication a
            WHERE a.user.id = :userId
            GROUP BY a.status
            """)
    List<StatusCount> countByStatusForUser(@Param("userId") Long userId);

    interface StatusCount {
        ApplicationStatus getStatus();

        long getTotal();
    }
}
