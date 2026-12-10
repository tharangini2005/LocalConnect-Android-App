package com.localconnect.app;
import androidx.room.*;
import java.util.List;
@Dao public interface JobDao {
 @Query("SELECT * FROM saved_jobs ORDER BY id") List<Job> all();
 @Insert(onConflict=OnConflictStrategy.REPLACE) void save(Job job);
 @Query("DELETE FROM saved_jobs WHERE id=:id") void remove(int id);
}
