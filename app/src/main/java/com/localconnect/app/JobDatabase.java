package com.localconnect.app;
import androidx.room.*;
@Database(entities={Job.class},version=1,exportSchema=false)
public abstract class JobDatabase extends RoomDatabase {public abstract JobDao jobs();}
