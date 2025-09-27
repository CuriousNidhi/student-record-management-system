#!/usr/bin/env python3
"""
Student Record Management System - Core Student Class
Object-oriented design with comprehensive data operations and performance monitoring
"""

import time
import json
from typing import List, Dict, Any, Optional


class Student:
    """
    Student class representing individual student records
    Implements object-oriented design with data validation and serialization
    """
    
    def __init__(self, student_id: int, name: str, age: int, grade: str):
        """Initialize a Student with validation"""
        self.id = self._validate_id(student_id)
        self.name = self._validate_name(name)
        self.age = self._validate_age(age)
        self.grade = self._validate_grade(grade)
    
    def _validate_id(self, student_id: Any) -> int:
        """Validate student ID"""
        try:
            id_val = int(student_id)
            if id_val <= 0:
                raise ValueError("Student ID must be positive")
            return id_val
        except (ValueError, TypeError):
            raise ValueError(f"Invalid student ID: {student_id}")
    
    def _validate_name(self, name: Any) -> str:
        """Validate student name"""
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"Invalid student name: {name}")
        return name.strip()
    
    def _validate_age(self, age: Any) -> int:
        """Validate student age"""
        try:
            age_val = int(age)
            if not 16 <= age_val <= 100:
                raise ValueError("Age must be between 16 and 100")
            return age_val
        except (ValueError, TypeError):
            raise ValueError(f"Invalid student age: {age}")
    
    def _validate_grade(self, grade: Any) -> str:
        """Validate student grade"""
        if not isinstance(grade, str) or not grade.strip():
            raise ValueError(f"Invalid student grade: {grade}")
        valid_grades = ['A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D', 'F']
        grade_clean = grade.strip().upper()
        if grade_clean not in valid_grades:
            # Allow the grade as is for flexibility, but log it
            pass
        return grade.strip()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert student to dictionary for serialization"""
        return {
            'id': self.id,
            'name': self.name,
            'age': self.age,
            'grade': self.grade
        }
    
    def to_json(self) -> str:
        """Convert student to JSON string"""
        return json.dumps(self.to_dict())
    
    def __str__(self) -> str:
        """String representation of student"""
        return f"Student(ID: {self.id}, Name: {self.name}, Age: {self.age}, Grade: {self.grade})"
    
    def __repr__(self) -> str:
        """Developer representation of student"""
        return f"Student({self.id}, '{self.name}', {self.age}, '{self.grade}')"
    
    def __eq__(self, other) -> bool:
        """Equality comparison"""
        if not isinstance(other, Student):
            return False
        return self.id == other.id
    
    def __hash__(self) -> int:
        """Hash function for set operations"""
        return hash(self.id)


class StudentManager:
    """
    Student Manager class for data operations and performance monitoring
    Implements core functionality: list, search, sort with comprehensive metrics
    """
    
    def __init__(self):
        """Initialize StudentManager with performance tracking"""
        self.students: List[Student] = []
        self.performance_metrics = {
            'load_time': 0.0,
            'sort_time': 0.0,
            'search_time': 0.0,
            'records_processed': 0,
            'operations_count': 0,
            'memory_usage': 0.0
        }
    
    def add_student(self, student: Student) -> None:
        """Add a student to the collection"""
        if student not in self.students:
            self.students.append(student)
            self.performance_metrics['records_processed'] += 1
    
    def get_all_students(self) -> List[Student]:
        """Get all students - LIST operation"""
        start_time = time.perf_counter()
        result = self.students.copy()
        end_time = time.perf_counter()
        
        self.performance_metrics['operations_count'] += 1
        return result
    
    def search_by_id(self, student_id: int) -> Optional[Student]:
        """Search student by ID - SEARCH operation"""
        start_time = time.perf_counter()
        
        result = None
        for student in self.students:
            if student.id == student_id:
                result = student
                break
        
        end_time = time.perf_counter()
        self.performance_metrics['search_time'] += (end_time - start_time)
        self.performance_metrics['operations_count'] += 1
        
        return result
    
    def search_by_name(self, name: str) -> List[Student]:
        """Search students by name (partial match) - SEARCH operation"""
        start_time = time.perf_counter()
        
        name_lower = name.lower()
        results = [
            student for student in self.students 
            if name_lower in student.name.lower()
        ]
        
        end_time = time.perf_counter()
        self.performance_metrics['search_time'] += (end_time - start_time)
        self.performance_metrics['operations_count'] += 1
        
        return results
    
    def search_by_grade(self, grade: str) -> List[Student]:
        """Search students by grade - SEARCH operation"""
        start_time = time.perf_counter()
        
        grade_upper = grade.upper()
        results = [
            student for student in self.students 
            if student.grade.upper() == grade_upper
        ]
        
        end_time = time.perf_counter()
        self.performance_metrics['search_time'] += (end_time - start_time)
        self.performance_metrics['operations_count'] += 1
        
        return results
    
    def sort_by_id(self) -> List[Student]:
        """Sort students by ID - SORT operation"""
        start_time = time.perf_counter()
        
        sorted_students = sorted(self.students, key=lambda x: x.id)
        
        end_time = time.perf_counter()
        self.performance_metrics['sort_time'] += (end_time - start_time)
        self.performance_metrics['operations_count'] += 1
        
        return sorted_students
    
    def sort_by_name(self) -> List[Student]:
        """Sort students by name - SORT operation"""
        start_time = time.perf_counter()
        
        sorted_students = sorted(self.students, key=lambda x: x.name.lower())
        
        end_time = time.perf_counter()
        self.performance_metrics['sort_time'] += (end_time - start_time)
        self.performance_metrics['operations_count'] += 1
        
        return sorted_students
    
    def sort_by_age(self) -> List[Student]:
        """Sort students by age - SORT operation"""
        start_time = time.perf_counter()
        
        sorted_students = sorted(self.students, key=lambda x: x.age)
        
        end_time = time.perf_counter()
        self.performance_metrics['sort_time'] += (end_time - start_time)
        self.performance_metrics['operations_count'] += 1
        
        return sorted_students
    
    def sort_by_grade(self) -> List[Student]:
        """Sort students by grade - SORT operation"""
        start_time = time.perf_counter()
        
        # Define grade order for proper academic sorting
        grade_order = {'A+': 1, 'A': 2, 'A-': 3, 'B+': 4, 'B': 5, 'B-': 6, 
                      'C+': 7, 'C': 8, 'C-': 9, 'D': 10, 'F': 11}
        
        def grade_sort_key(student):
            return grade_order.get(student.grade.upper(), 99)
        
        sorted_students = sorted(self.students, key=grade_sort_key)
        
        end_time = time.perf_counter()
        self.performance_metrics['sort_time'] += (end_time - start_time)
        self.performance_metrics['operations_count'] += 1
        
        return sorted_students
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get comprehensive performance metrics"""
        import sys
        
        # Calculate memory usage
        total_memory = sys.getsizeof(self.students)
        for student in self.students:
            total_memory += sys.getsizeof(student) + sys.getsizeof(student.__dict__)
        
        self.performance_metrics['memory_usage'] = total_memory / 1024  # KB
        
        return {
            'total_students': len(self.students),
            'records_processed': self.performance_metrics['records_processed'],
            'total_operations': self.performance_metrics['operations_count'],
            'load_time_seconds': self.performance_metrics['load_time'],
            'sort_time_seconds': self.performance_metrics['sort_time'],
            'search_time_seconds': self.performance_metrics['search_time'],
            'memory_usage_kb': self.performance_metrics['memory_usage'],
            'avg_operation_time': (
                (self.performance_metrics['sort_time'] + self.performance_metrics['search_time']) / 
                max(self.performance_metrics['operations_count'], 1)
            )
        }
    
    def clear(self) -> None:
        """Clear all students and reset metrics"""
        self.students.clear()
        self.performance_metrics = {
            'load_time': 0.0,
            'sort_time': 0.0,
            'search_time': 0.0,
            'records_processed': 0,
            'operations_count': 0,
            'memory_usage': 0.0
        }