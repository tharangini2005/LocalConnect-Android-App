package com.localconnect.app;
import retrofit2.Call;
import retrofit2.http.GET;
import java.util.List;
public interface ApiService {@GET("jobs") Call<List<Job>> jobs();}
