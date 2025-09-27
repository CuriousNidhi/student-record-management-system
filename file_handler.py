#!/usr/bin/env python3
"""
File Handler Module - CSV Reading and Writing with Performance Monitoring
Implements robust file I/O operations with comprehensive error handling
"""

import csv
import time
import os
import logging
from typing import List, Dict, Any, Optional
from student_system import Student, StudentManager


class FileHandler:
    """
    File handling class for CSV operations with performance monitoring
    Implements reusable I/O components with error handling and logging
    """
    
    def __init__(self):
        """Initialize FileHandler with performance tracking"""
        self.performance_metrics = {
            'load_time': 0.0,
            'save_time': 0.0,
            'records_loaded': 0,
            'records_saved': 0,
            'files_processed': 0
        }
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    def load_students_from_csv(self, file_path: str, manager: StudentManager) -> bool:
        """
        Load students from CSV file with comprehensive error handling and performance monitoring
        
        Args:
            file_path: Path to the CSV file
            manager: StudentManager instance to populate
            
        Returns:
            bool: True if successful, False otherwise
        """
        start_time = time.perf_counter()
        
        try:
            # Validate file exists
            if not os.path.exists(file_path):
                self.logger.error(f"File not found: {file_path}")
                return False
            
            # Check file size for performance monitoring
            file_size = os.path.getsize(file_path)
            self.logger.info(f"Loading file: {file_path} (Size: {file_size} bytes)")
            
            records_loaded = 0
            errors_encountered = 0
            
            with open(file_path, 'r', newline='', encoding='utf-8') as csvfile:
                # Detect delimiter
                sample = csvfile.read(1024)
                csvfile.seek(0)
                sniffer = csv.Sniffer()
                delimiter = sniffer.sniff(sample).delimiter
                
                reader = csv.DictReader(csvfile, delimiter=delimiter)
                
                # Validate required columns
                required_columns = {'id', 'name', 'age', 'grade'}
                if not required_columns.issubset(set(reader.fieldnames or [])):
                    missing = required_columns - set(reader.fieldnames or [])
                    self.logger.error(f"Missing required columns: {missing}")
                    return False
                
                # Process each row
                for row_num, row in enumerate(reader, start=2):  # Start at 2 for header
                    try:
                        student = Student(
                            student_id=row['id'],
                            name=row['name'],
                            age=row['age'],
                            grade=row['grade']
                        )
                        manager.add_student(student)
                        records_loaded += 1
                        
                    except (ValueError, KeyError) as e:
                        errors_encountered += 1
                        self.logger.warning(f"Row {row_num}: Invalid data - {e}")
                        continue
            
            end_time = time.perf_counter()
            load_time = end_time - start_time
            
            # Update performance metrics
            self.performance_metrics['load_time'] = load_time
            self.performance_metrics['records_loaded'] = records_loaded
            self.performance_metrics['files_processed'] += 1
            manager.performance_metrics['load_time'] = load_time
            
            # Log results
            self.logger.info(f"Successfully loaded {records_loaded} students in {load_time:.4f} seconds")
            if errors_encountered > 0:
                self.logger.warning(f"Encountered {errors_encountered} invalid records")
            
            return records_loaded > 0
            
        except Exception as e:
            self.logger.error(f"Failed to load students from {file_path}: {e}")
            return False
    
    def save_students_to_csv(self, file_path: str, students: List[Student]) -> bool:
        """
        Save students to CSV file with performance monitoring
        
        Args:
            file_path: Output file path
            students: List of Student objects to save
            
        Returns:
            bool: True if successful, False otherwise
        """
        start_time = time.perf_counter()
        
        try:
            self.logger.info(f"Saving {len(students)} students to {file_path}")
            
            with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['id', 'name', 'age', 'grade']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                # Write header
                writer.writeheader()
                
                # Write student data
                records_saved = 0
                for student in students:
                    try:
                        writer.writerow(student.to_dict())
                        records_saved += 1
                    except Exception as e:
                        self.logger.error(f"Failed to write student {student.id}: {e}")
                        continue
            
            end_time = time.perf_counter()
            save_time = end_time - start_time
            
            # Update performance metrics
            self.performance_metrics['save_time'] = save_time
            self.performance_metrics['records_saved'] = records_saved
            
            # Verify file was created and has content
            if os.path.exists(file_path):
                file_size = os.path.getsize(file_path)
                self.logger.info(f"Successfully saved {records_saved} students in {save_time:.4f} seconds")
                self.logger.info(f"Output file size: {file_size} bytes")
                return True
            else:
                self.logger.error("Output file was not created")
                return False
                
        except Exception as e:
            self.logger.error(f"Failed to save students to {file_path}: {e}")
            return False
    
    def create_sample_data(self, file_path: str, num_records: int = 50) -> bool:
        """
        Create sample student data for testing
        
        Args:
            file_path: Output file path
            num_records: Number of sample records to create
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            sample_students = []
            
            # Sample data with variety
            names = [
                "Alice Johnson", "Bob Smith", "Charlie Brown", "Diana Prince", "Edward Norton",
                "Fiona Miller", "George Wilson", "Hannah Davis", "Ian Campbell", "Julia Roberts",
                "Kevin Hart", "Lisa Anderson", "Michael Jordan", "Nancy Drew", "Oscar Wilde",
                "Patricia Lee", "Quincy Jones", "Rachel Green", "Steven King", "Tina Turner",
                "Ulysses Grant", "Victoria Beckham", "William Shakespeare", "Xena Warrior", "Yoda Master",
                "Zoe Saldana", "Adam Sandler", "Betty White", "Chris Evans", "Denzel Washington",
                "Emma Stone", "Frank Sinatra", "Grace Kelly", "Henry Ford", "Irene Adler",
                "Jack Sparrow", "Katherine Hepburn", "Leonardo DiCaprio", "Marilyn Monroe", "Napoleon Bonaparte",
                "Oprah Winfrey", "Pablo Picasso", "Queen Elizabeth", "Robert Downey", "Scarlett Johansson",
                "Tom Hanks", "Uma Thurman", "Vincent Van Gogh", "Winston Churchill", "Ximena Rodriguez"
            ]
            
            grades = ['A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'A+', 'C-', 'D', 'F']
            ages = [18, 19, 20, 21, 22]
            
            for i in range(min(num_records, len(names))):
                student = Student(
                    student_id=i + 1,
                    name=names[i],
                    age=ages[i % len(ages)],
                    grade=grades[i % len(grades)]
                )
                sample_students.append(student)
            
            return self.save_students_to_csv(file_path, sample_students)
            
        except Exception as e:
            self.logger.error(f"Failed to create sample data: {e}")
            return False
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get file handling performance metrics"""
        return {
            'load_time_seconds': self.performance_metrics['load_time'],
            'save_time_seconds': self.performance_metrics['save_time'],
            'records_loaded': self.performance_metrics['records_loaded'],
            'records_saved': self.performance_metrics['records_saved'],
            'files_processed': self.performance_metrics['files_processed'],
            'load_throughput_rps': (
                self.performance_metrics['records_loaded'] / 
                max(self.performance_metrics['load_time'], 0.001)
            ),
            'save_throughput_rps': (
                self.performance_metrics['records_saved'] / 
                max(self.performance_metrics['save_time'], 0.001)
            )
        }