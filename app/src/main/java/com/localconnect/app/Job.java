package com.localconnect.app;
import androidx.room.Entity;
import androidx.room.PrimaryKey;
@Entity(tableName="saved_jobs")
public class Job {
 @PrimaryKey public int id;
 public String title, company, city, category, salary, description;
 public Job(int id,String title,String company,String city,String category,String salary,String description){this.id=id;this.title=title;this.company=company;this.city=city;this.category=category;this.salary=salary;this.description=description;}
}
