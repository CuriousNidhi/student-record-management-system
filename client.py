#!/usr/bin/env python3
"""
WebSocket Client - Student Record Management System
Client application with comprehensive data operations and WebSocket communication
"""

import asyncio
import websockets
import json
import time
import logging
import sys
from typing import List, Dict, Any, Optional
from student_system import Student, StudentManager
from file_handler import FileHandler


class StudentWebSocketClient:
    """
    WebSocket Client for sending student data with performance monitoring
    Implements comprehensive data operations and async communication
    """
    
    def __init__(self, server_uri: str = "ws://localhost:8765"):
        """Initialize WebSocket client"""
        self.server_uri = server_uri
        self.student_manager = StudentManager()
        self.file_handler = FileHandler()
        
        # Performance tracking
        self.performance_metrics = {
            'session_start_time': time.perf_counter(),
            'total_operations': 0,
            'websocket_transmissions': 0,
            'total_transmission_time': 0.0
        }
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - CLIENT - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    async def send_data_to_server(self, students: List[Student]) -> bool:
        """
        Send student data to WebSocket server with comprehensive error handling
        
        Args:
            students: List of Student objects to send
            
        Returns:
            bool: True if transmission successful, False otherwise
        """
        if not students:
            self.logger.error("No students to send")
            return False
        
        transmission_start = time.perf_counter()
        
        try:
            self.logger.info(f"Connecting to WebSocket server: {self.server_uri}")
            
            async with websockets.connect(
                self.server_uri,
                ping_interval=20,
                ping_timeout=10,
                close_timeout=10
            ) as websocket:
                self.logger.info("Connected to WebSocket server")
                
                # Prepare data for transmission
                data = [student.to_dict() for student in students]
                message = json.dumps(data)
                
                # Send data
                await websocket.send(message)
                self.logger.info(f"Sent {len(students)} student records")
                
                # Wait for server response
                response = await websocket.recv()
                response_data = json.loads(response)
                
                transmission_end = time.perf_counter()
                transmission_time = transmission_end - transmission_start
                
                # Update performance metrics
                self.performance_metrics['websocket_transmissions'] += 1
                self.performance_metrics['total_transmission_time'] += transmission_time
                
                # Log results
                if response_data.get('status') == 'success':
                    self.logger.info(f"Server response: {response_data.get('message', 'Success')}")
                    self.logger.info(f"Transmission completed in {transmission_time:.4f} seconds")
                    
                    # Display server metrics if available
                    if 'server_metrics' in response_data:
                        metrics = response_data['server_metrics']
                        self.logger.info(f"Server throughput: {metrics.get('throughput_rps', 0):.2f} records/second")
                    
                    return True
                else:
                    self.logger.error(f"Server error: {response_data.get('message', 'Unknown error')}")
                    return False
                
        except ConnectionRefusedError:
            self.logger.error("Connection refused - Server not running")
            self.logger.info("💡 Start the server first: python server.py")
            return False
        except websockets.exceptions.ConnectionClosed:
            self.logger.error("Connection closed unexpectedly")
            return False
        except json.JSONDecodeError as e:
            self.logger.error(f"Invalid JSON response from server: {e}")
            return False
        except Exception as e:
            self.logger.error(f"WebSocket transmission failed: {e}")
            return False
    
    def display_menu(self):
        """Display interactive menu"""
        print("\n" + "=" * 70)
        print("🎓 STUDENT RECORD MANAGEMENT SYSTEM - CLIENT")
        print("=" * 70)
        print("1.  List all students")
        print("2.  Search student by ID")
        print("3.  Search students by name") 
        print("4.  Search students by grade")
        print("5.  Sort students by ID")
        print("6.  Sort students by name")
        print("7.  Sort students by age")
        print("8.  Sort students by grade")
        print("9.  Send data over WebSocket")
        print("10. Save students to CSV")
        print("11. Load students from CSV")
        print("12. Show performance statistics")
        print("13. Exit")
        print("=" * 70)
    
    def print_students(self, students: List[Student], title: str = "Students"):
        """Print formatted list of students"""
        if not students:
            print(f"📋 {title}: No students found")
            return
        
        print(f"📋 {title} ({len(students)} records):")
        print("-" * 60)
        for i, student in enumerate(students, 1):
            print(f"{i:3d}. {student}")
    
    def get_comprehensive_metrics(self) -> Dict[str, Any]:
        """Get comprehensive performance metrics from all components"""
        session_time = time.perf_counter() - self.performance_metrics['session_start_time']
        
        # Get metrics from all components
        student_metrics = self.student_manager.get_performance_metrics()
        file_metrics = self.file_handler.get_performance_metrics()
        
        return {
            'session_duration_seconds': session_time,
            'total_operations_performed': self.performance_metrics['total_operations'],
            'websocket_transmissions': self.performance_metrics['websocket_transmissions'],
            'avg_transmission_time': (
                self.performance_metrics['total_transmission_time'] / 
                max(self.performance_metrics['websocket_transmissions'], 1)
            ),
            'student_operations': student_metrics,
            'file_operations': file_metrics,
            'overall_throughput': student_metrics['total_students'] / max(session_time, 1)
        }
    
    async def run_interactive_client(self):
        """Run the interactive client application"""
        self.logger.info("Starting Student Record Management System Client")
        print("🚀 Student Record Management System - Interactive Client")
        print("=" * 70)
        
        # Try to load existing data
        if self.file_handler.load_students_from_csv("students.txt", self.student_manager):
            students_count = len(self.student_manager.get_all_students())
            print(f"✅ Loaded {students_count} students from students.txt")
        else:
            print("⚠️  No existing data found. You can load data using option 11.")
        
        while True:
            try:
                self.display_menu()
                choice = input("Enter your choice (1-13): ").strip()
                
                print("\n" + "-" * 50)
                self.performance_metrics['total_operations'] += 1
                
                if choice == '1':
                    # List all students
                    students = self.student_manager.get_all_students()
                    self.print_students(students, "All Students")
                
                elif choice == '2':
                    # Search by ID
                    try:
                        student_id = int(input("Enter student ID: "))
                        student = self.student_manager.search_by_id(student_id)
                        if student:
                            print(f"✅ Found: {student}")
                        else:
                            print("❌ Student not found")
                    except ValueError:
                        print("❌ Invalid ID. Please enter a number.")
                
                elif choice == '3':
                    # Search by name
                    name = input("Enter student name (or part of name): ").strip()
                    if name:
                        students = self.student_manager.search_by_name(name)
                        self.print_students(students, f"Students matching '{name}'")
                    else:
                        print("❌ Please enter a name to search")
                
                elif choice == '4':
                    # Search by grade
                    grade = input("Enter grade (A, B, C, etc.): ").strip()
                    if grade:
                        students = self.student_manager.search_by_grade(grade)
                        self.print_students(students, f"Students with grade '{grade}'")
                    else:
                        print("❌ Please enter a grade to search")
                
                elif choice == '5':
                    # Sort by ID
                    students = self.student_manager.sort_by_id()
                    self.print_students(students[:10], "Students sorted by ID (first 10)")
                    print("✅ Students sorted by ID")
                
                elif choice == '6':
                    # Sort by name
                    students = self.student_manager.sort_by_name()
                    self.print_students(students[:10], "Students sorted by name (first 10)")
                    print("✅ Students sorted by name")
                
                elif choice == '7':
                    # Sort by age
                    students = self.student_manager.sort_by_age()
                    self.print_students(students[:10], "Students sorted by age (first 10)")
                    print("✅ Students sorted by age")
                
                elif choice == '8':
                    # Sort by grade
                    students = self.student_manager.sort_by_grade()
                    self.print_students(students[:10], "Students sorted by grade (first 10)")
                    print("✅ Students sorted by grade")
                
                elif choice == '9':
                    # Send data over WebSocket
                    students = self.student_manager.get_all_students()
                    if students:
                        print(f"📡 Sending {len(students)} students to WebSocket server...")
                        success = await self.send_data_to_server(students)
                        if success:
                            print("✅ Data sent successfully!")
                        else:
                            print("❌ Failed to send data")
                    else:
                        print("❌ No students to send. Load data first (option 11)")
                
                elif choice == '10':
                    # Save to CSV
                    students = self.student_manager.get_all_students()
                    if students:
                        filename = input("Enter filename (default: students_output.csv): ").strip()
                        if not filename:
                            filename = "students_output.csv"
                        
                        if self.file_handler.save_students_to_csv(filename, students):
                            print(f"✅ Saved {len(students)} students to {filename}")
                        else:
                            print(f"❌ Failed to save to {filename}")
                    else:
                        print("❌ No students to save. Load data first (option 11)")
                
                elif choice == '11':
                    # Load from CSV
                    filename = input("Enter filename (default: students.txt): ").strip()
                    if not filename:
                        filename = "students.txt"
                    
                    # Clear existing data
                    self.student_manager.clear()
                    
                    if self.file_handler.load_students_from_csv(filename, self.student_manager):
                        students_count = len(self.student_manager.get_all_students())
                        print(f"✅ Loaded {students_count} students from {filename}")
                    else:
                        print(f"❌ Failed to load from {filename}")
                
                elif choice == '12':
                    # Show performance statistics
                    metrics = self.get_comprehensive_metrics()
                    
                    print("📊 COMPREHENSIVE PERFORMANCE STATISTICS")
                    print("=" * 60)
                    print(f"🕒 Session Duration: {metrics['session_duration_seconds']:.2f} seconds")
                    print(f"🔢 Total Operations: {metrics['total_operations_performed']}")
                    print(f"🌐 WebSocket Transmissions: {metrics['websocket_transmissions']}")
                    print(f"⏱️  Avg Transmission Time: {metrics['avg_transmission_time']:.4f} seconds")
                    print(f"📈 Overall Throughput: {metrics['overall_throughput']:.2f} records/second")
                    
                    print(f"\n📚 STUDENT OPERATIONS:")
                    student_ops = metrics['student_operations']
                    print(f"   📋 Total Students: {student_ops['total_students']}")
                    print(f"   🔍 Search Time: {student_ops['search_time_seconds']:.4f} seconds")
                    print(f"   📊 Sort Time: {student_ops['sort_time_seconds']:.4f} seconds")
                    print(f"   💾 Memory Usage: {student_ops['memory_usage_kb']:.2f} KB")
                    
                    print(f"\n📁 FILE OPERATIONS:")
                    file_ops = metrics['file_operations']
                    print(f"   📥 Load Time: {file_ops['load_time_seconds']:.4f} seconds")
                    print(f"   📤 Save Time: {file_ops['save_time_seconds']:.4f} seconds")
                    print(f"   📊 Load Throughput: {file_ops['load_throughput_rps']:.2f} records/second")
                    print(f"   📊 Save Throughput: {file_ops['save_throughput_rps']:.2f} records/second")
                
                elif choice == '13':
                    # Exit
                    print("👋 Exiting Student Record Management System...")
                    metrics = self.get_comprehensive_metrics()
                    
                    print(f"\n📊 FINAL SESSION SUMMARY:")
                    print(f"   🕒 Total Time: {metrics['session_duration_seconds']:.2f} seconds")
                    print(f"   🔢 Operations: {metrics['total_operations_performed']}")
                    print(f"   📋 Students Processed: {metrics['student_operations']['total_students']}")
                    print(f"   🌐 WebSocket Sends: {metrics['websocket_transmissions']}")
                    print("✅ Session completed successfully!")
                    break
                
                else:
                    print("❌ Invalid choice! Please enter a number between 1-13.")
                
                input("\nPress Enter to continue...")
                
            except KeyboardInterrupt:
                print("\n🛑 Operation interrupted by user")
                break
            except Exception as e:
                self.logger.error(f"Unexpected error: {e}")
                print(f"❌ An error occurred: {e}")


async def main():
    """Main client entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Student Record WebSocket Client")
    parser.add_argument("--server", default="ws://localhost:8765", help="WebSocket server URI")
    
    args = parser.parse_args()
    
    client = StudentWebSocketClient(server_uri=args.server)
    await client.run_interactive_client()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Client stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Client failed to start: {e}")
        sys.exit(1)