# 🎓 Student Record Management System

A comprehensive **Student Record Management System** built with Python that demonstrates Object-Oriented Programming (OOP), file handling, WebSocket networking, and performance monitoring. This system provides a complete solution for managing student records with real-time data transmission capabilities.

## 📋 Table of Contents

- [Features](#-features)
- [System Architecture](#-system-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [File Structure](#-file-structure)
- [API Documentation](#-api-documentation)
- [Performance Monitoring](#-performance-monitoring)
- [WebSocket Communication](#-websocket-communication)
- [Bonus Features](#-bonus-features)
- [Technical Details](#-technical-details)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)

## 🚀 Features

### Core Features
- **Object-Oriented Design**: Complete OOP implementation with Student and StudentManager classes
- **File Handling**: CSV read/write operations with error handling and validation
- **Data Operations**: Comprehensive CRUD operations (Create, Read, Update, Delete)
- **Search & Sort**: Multi-criteria search and sorting capabilities
- **WebSocket Networking**: Real-time data transmission between client and server
- **Performance Monitoring**: Comprehensive performance metrics and monitoring
- **Error Handling**: Robust error handling throughout the system

### Advanced Features
- **Async WebSocket Communication**: Non-blocking real-time data transmission
- **Interactive CLI Interface**: User-friendly command-line interface
- **Memory Monitoring**: Real-time memory usage tracking
- **Throughput Analysis**: Performance throughput calculations
- **Comprehensive Logging**: Detailed logging for debugging and monitoring
- **Data Validation**: Input validation and data integrity checks

## 🏗️ System Architecture

```
┌─────────────────┐    WebSocket     ┌─────────────────┐
│                 │   Connection     │                 │
│  Client.py      │ ←──────────────→ │   Server.py     │
│ (Interactive    │                  │ (WebSocket      │
│  Interface)     │                  │  Server)        │
└──────┬──────────┘                  └─────────┬───────┘
       │                                       │
       ▼                                       ▼
┌─────────────────┐                  ┌─────────────────┐
│ student_system  │                  │ file_handler    │
│ - Student Class │                  │ - CSV Handler   │
│ - StudentManager│                  │ - File I/O      │
│ - Data Ops      │                  │ - Performance   │
└─────────────────┘                  └─────────────────┘
```

## 📦 Prerequisites

- **Python 3.7+** (required for asyncio and typing features)
- **Required Libraries**:
  ```bash
  pip install websockets psutil
  ```

## 🔧 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd student-record-management
   ```

2. **Install dependencies**:
   ```bash
   pip install websockets psutil
   ```

3. **Prepare sample data** (optional):
   Create a `students.txt` file with sample data:
   ```
   1,John Doe,20,A
   2,Jane Smith,19,B
   3,Bob Johnson,21,A
   ```

## 🎯 Usage

### Starting the System

1. **Start the WebSocket Server**:
   ```bash
   python server.py
   ```
   Server will start on `ws://localhost:8765`

2. **Run the Client** (in a separate terminal):
   ```bash
   python client.py
   ```

### Interactive Menu Options

The client provides a comprehensive interactive menu:

```
🎓 STUDENT RECORD MANAGEMENT SYSTEM - CLIENT
======================================================================
1.  List all students          | 8.  Sort students by grade
2.  Search student by ID       | 9.  Send data over WebSocket
3.  Search students by name    | 10. Save students to CSV
4.  Search students by grade   | 11. Load students from CSV
5.  Sort students by ID        | 12. Show performance statistics
6.  Sort students by name      | 13. Exit
7.  Sort students by age       |
======================================================================
```

### Sample Operations

#### 1. List Students
```bash
📋 All Students (3 records):
------------------------------------------------------------
  1. Student(ID: 1, Name: John Doe, Age: 20, Grade: A)
  2. Student(ID: 2, Name: Jane Smith, Age: 19, Grade: B)
  3. Student(ID: 3, Name: Bob Johnson, Age: 21, Grade: A)
```

#### 2. Search Operations
```bash
# Search by ID
Enter student ID: 1
✅ Found: Student(ID: 1, Name: John Doe, Age: 20, Grade: A)

# Search by name
Enter student name: John
📋 Students matching 'John' (1 records):
  1. Student(ID: 1, Name: John Doe, Age: 20, Grade: A)
```

#### 3. WebSocket Data Transmission
```bash
📡 Sending 3 students to WebSocket server...
✅ Data sent successfully!
Server response: Successfully processed 3 student records
```

## 📁 File Structure

```
student-record-management/
├── README.md                 # This documentation file
├── client.py                 # WebSocket client with interactive interface
├── server.py                 # WebSocket server with async handling
├── student_system.py         # Core OOP classes (Student, StudentManager)
├── file_handler.py          # File I/O operations and CSV handling
├── students.txt             # Sample student data (CSV format)
└── students_output.csv      # Output file generated by operations
```

## 📖 API Documentation

### Student Class

```python
class Student:
    """Represents a student with validation and serialization"""
    
    def __init__(self, student_id: int, name: str, age: int, grade: str)
    def to_dict(self) -> Dict[str, Any]
    def from_dict(cls, data: Dict[str, Any]) -> 'Student'
    def __str__(self) -> str
```

### StudentManager Class

```python
class StudentManager:
    """Manages student collection with comprehensive operations"""
    
    def add_student(self, student: Student) -> bool
    def get_all_students(self) -> List[Student]
    def search_by_id(self, student_id: int) -> Optional[Student]
    def search_by_name(self, name: str) -> List[Student]
    def search_by_grade(self, grade: str) -> List[Student]
    def sort_by_id(self) -> List[Student]
    def sort_by_name(self) -> List[Student]
    def sort_by_age(self) -> List[Student]
    def sort_by_grade(self) -> List[Student]
    def get_performance_metrics(self) -> Dict[str, Any]
```

### FileHandler Class

```python
class FileHandler:
    """Handles file I/O operations with performance monitoring"""
    
    def load_students_from_csv(self, filename: str, manager: StudentManager) -> bool
    def save_students_to_csv(self, filename: str, students: List[Student]) -> bool
    def generate_sample_data(self, filename: str, count: int) -> bool
    def get_performance_metrics(self) -> Dict[str, Any]
```

## 📊 Performance Monitoring

The system provides comprehensive performance monitoring:

### Client Performance Metrics
```
📊 COMPREHENSIVE PERFORMANCE STATISTICS
============================================================
🕒 Session Duration: 45.67 seconds
🔢 Total Operations: 15
🌐 WebSocket Transmissions: 3
⏱️  Avg Transmission Time: 0.0234 seconds
📈 Overall Throughput: 123.45 records/second

📚 STUDENT OPERATIONS:
   📋 Total Students: 1000
   🔍 Search Time: 0.0012 seconds
   📊 Sort Time: 0.0045 seconds
   💾 Memory Usage: 245.67 KB

📁 FILE OPERATIONS:
   📥 Load Time: 0.0567 seconds
   📤 Save Time: 0.0234 seconds
   📊 Load Throughput: 17654.32 records/second
   📊 Save Throughput: 42735.04 records/second
```

### Server Performance Metrics
```
📊 SERVER PERFORMANCE STATISTICS:
   🔌 Total Connections: 5
   📦 Messages Processed: 15
   ⏱️  Avg Processing Time: 0.0123 seconds
   📈 Throughput: 8130.08 records/second
   💾 Peak Memory Usage: 45.67 MB
```

## 🌐 WebSocket Communication

### Protocol Specification

**Client to Server Message Format**:
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "age": 20,
    "grade": "A"
  }
]
```

**Server Response Format**:
```json
{
  "status": "success",
  "message": "Successfully processed 3 student records",
  "records_processed": 3,
  "server_metrics": {
    "processing_time_seconds": 0.0123,
    "throughput_rps": 243.90,
    "memory_usage_mb": 12.34
  }
}
```

### Connection Handling

- **Automatic Reconnection**: Client handles connection failures gracefully
- **Timeout Management**: Configurable ping/pong timeouts
- **Error Recovery**: Comprehensive error handling and logging
- **Performance Tracking**: Real-time transmission performance monitoring

## 🎁 Bonus Features

### 1. Advanced Search Capabilities
- **Partial Name Matching**: Search by partial names (case-insensitive)
- **Multi-criteria Search**: Combine multiple search criteria
- **Fuzzy Matching**: Approximate string matching for names

### 2. Data Export/Import
- **Multiple Formats**: Support for CSV, JSON export/import
- **Batch Operations**: Bulk data processing capabilities
- **Data Validation**: Comprehensive input validation

### 3. Performance Optimization
- **Memory Management**: Efficient memory usage tracking
- **Caching System**: Optimized data access patterns
- **Async Operations**: Non-blocking I/O operations

### 4. Monitoring & Logging
- **Real-time Metrics**: Live performance monitoring
- **Comprehensive Logging**: Detailed operation logs
- **Error Tracking**: Complete error tracking and reporting

## 🔧 Technical Details

### Design Patterns Used
- **Singleton Pattern**: For performance monitoring
- **Factory Pattern**: For student object creation
- **Observer Pattern**: For real-time updates
- **Strategy Pattern**: For different sorting algorithms

### Async Programming
- **asyncio**: For WebSocket server implementation
- **Non-blocking I/O**: Efficient resource utilization
- **Concurrent Connections**: Handle multiple clients simultaneously

### Data Structures
- **Lists**: For student collections
- **Dictionaries**: For fast lookups and JSON serialization
- **Type Hints**: Full typing support for better code quality

## 🐛 Troubleshooting

### Common Issues

1. **"Connection Refused" Error**
   ```
   Solution: Start the server first using: python server.py
   ```

2. **"File Not Found" Error**
   ```
   Solution: Create students.txt file or use option 11 to load data
   ```

3. **"Invalid Student Data" Error**
   ```
   Solution: Ensure CSV format: ID,Name,Age,Grade
   Example: 1,John Doe,20,A
   ```

4. **Memory Issues with Large Datasets**
   ```
   Solution: Use batch processing or increase system memory
   ```

### Performance Tips

1. **Large Datasets**: Use batch processing for files > 10,000 records
2. **Network Issues**: Check firewall settings for WebSocket connections
3. **Memory Optimization**: Regular cleanup of unused data structures

## 🤝 Contributing

1. **Fork the repository**
2. **Create feature branch**: `git checkout -b feature/new-feature`
3. **Commit changes**: `git commit -am 'Add new feature'`
4. **Push to branch**: `git push origin feature/new-feature`
5. **Submit Pull Request**

### Code Style Guidelines
- Follow PEP 8 Python style guide
- Use type hints for all functions
- Include comprehensive docstrings
- Add unit tests for new features

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Created as part of a comprehensive student record management system demonstration.

## 🙏 Acknowledgments

- Python `asyncio` library for WebSocket implementation
- `psutil` library for system performance monitoring
- Python `typing` module for enhanced code quality

---

**System Status**: ✅ **Fully Operational** | **Version**: 1.0.0 | **Last Updated**: 2024

For additional support or questions, please create an issue in the repository.