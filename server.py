#!/usr/bin/env python3
"""
WebSocket Server - Student Record Management System
Async server for receiving student data and saving to CSV with performance monitoring
"""

import asyncio
import websockets
import json
import time
import logging
import sys
from typing import Dict, Any
from file_handler import FileHandler
from student_system import Student


class StudentWebSocketServer:
    """
    WebSocket Server for receiving student data with comprehensive error handling
    Implements async communication and performance monitoring
    """
    
    def __init__(self, host: str = "localhost", port: int = 8765, output_file: str = "output.csv"):
        """Initialize WebSocket server"""
        self.host = host
        self.port = port
        self.output_file = output_file
        self.file_handler = FileHandler()
        
        # Performance tracking
        self.performance_metrics = {
            'server_start_time': 0.0,
            'total_connections': 0,
            'total_records_received': 0,
            'total_transmission_time': 0.0,
            'total_save_time': 0.0,
            'active_connections': 0
        }
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - SERVER - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    async def handle_client(self, websocket):
        """
        Handle individual client connections with comprehensive error handling
        
        Args:
            websocket: WebSocket connection
        """
        client_address = f"{websocket.remote_address[0]}:{websocket.remote_address[1]}"
        connection_start = time.perf_counter()
        
        self.performance_metrics['total_connections'] += 1
        self.performance_metrics['active_connections'] += 1
        
        self.logger.info(f"Client connected: {client_address}")
        
        try:
            async for message in websocket:
                transmission_start = time.perf_counter()
                
                # Process received data
                success = await self.process_student_data(message, client_address)
                
                transmission_end = time.perf_counter()
                transmission_time = transmission_end - transmission_start
                self.performance_metrics['total_transmission_time'] += transmission_time
                
                # Send response back to client
                response = {
                    "status": "success" if success else "error",
                    "message": f"Processed student data successfully" if success else "Failed to process data",
                    "processing_time": transmission_time,
                    "output_file": self.output_file if success else None,
                    "server_metrics": self.get_current_metrics()
                }
                
                try:
                    await websocket.send(json.dumps(response))
                    self.logger.info(f"Response sent to {client_address} in {transmission_time:.4f}s")
                except Exception as e:
                    self.logger.error(f"Failed to send response to {client_address}: {e}")
                
        except websockets.exceptions.ConnectionClosed:
            self.logger.info(f"Client disconnected: {client_address}")
        except Exception as e:
            self.logger.error(f"Error handling client {client_address}: {e}")
        finally:
            self.performance_metrics['active_connections'] -= 1
            connection_end = time.perf_counter()
            connection_duration = connection_end - connection_start
            self.logger.info(f"Connection {client_address} lasted {connection_duration:.4f}s")
    
    async def process_student_data(self, message: str, client_address: str) -> bool:
        """
        Process received student data and save to CSV
        
        Args:
            message: JSON message containing student data
            client_address: Client address for logging
            
        Returns:
            bool: True if processing successful, False otherwise
        """
        try:
            # Parse JSON data
            data = json.loads(message)
            
            if not isinstance(data, list):
                self.logger.error(f"Invalid data format from {client_address}: expected list")
                return False
            
            # Convert to Student objects
            students = []
            for item in data:
                try:
                    student = Student(
                        student_id=item['id'],
                        name=item['name'],
                        age=item['age'],
                        grade=item['grade']
                    )
                    students.append(student)
                except (KeyError, ValueError) as e:
                    self.logger.warning(f"Invalid student data from {client_address}: {e}")
                    continue
            
            if not students:
                self.logger.error(f"No valid student data received from {client_address}")
                return False
            
            self.logger.info(f"Received {len(students)} valid student records from {client_address}")
            
            # Save to CSV with performance monitoring
            save_start = time.perf_counter()
            success = self.file_handler.save_students_to_csv(self.output_file, students)
            save_end = time.perf_counter()
            
            save_time = save_end - save_start
            self.performance_metrics['total_save_time'] += save_time
            self.performance_metrics['total_records_received'] += len(students)
            
            if success:
                self.logger.info(f"Saved {len(students)} records to {self.output_file} in {save_time:.4f}s")
            else:
                self.logger.error(f"Failed to save records to {self.output_file}")
            
            return success
            
        except json.JSONDecodeError as e:
            self.logger.error(f"Invalid JSON from {client_address}: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Error processing data from {client_address}: {e}")
            return False
    
    def get_current_metrics(self) -> Dict[str, Any]:
        """Get current server performance metrics"""
        current_time = time.perf_counter()
        uptime = current_time - self.performance_metrics['server_start_time']
        
        return {
            'uptime_seconds': uptime,
            'total_connections': self.performance_metrics['total_connections'],
            'active_connections': self.performance_metrics['active_connections'],
            'total_records_received': self.performance_metrics['total_records_received'],
            'avg_transmission_time': (
                self.performance_metrics['total_transmission_time'] / 
                max(self.performance_metrics['total_connections'], 1)
            ),
            'avg_save_time': (
                self.performance_metrics['total_save_time'] / 
                max(self.performance_metrics['total_connections'], 1)
            ),
            'throughput_rps': (
                self.performance_metrics['total_records_received'] / max(uptime, 1)
            )
        }
    
    async def start_server(self):
        """Start the WebSocket server with comprehensive logging"""
        self.performance_metrics['server_start_time'] = time.perf_counter()
        
        self.logger.info("=" * 70)
        self.logger.info("STUDENT RECORD MANAGEMENT SYSTEM - WEBSOCKET SERVER")
        self.logger.info("=" * 70)
        self.logger.info(f"Host: {self.host}")
        self.logger.info(f"Port: {self.port}")
        self.logger.info(f"Output File: {self.output_file}")
        self.logger.info(f"Python Version: {sys.version}")
        self.logger.info("=" * 70)
        
        try:
            # Start WebSocket server
            server = await websockets.serve(
                self.handle_client,
                self.host,
                self.port,
                ping_interval=20,  # Keep connections alive
                ping_timeout=10,
                close_timeout=10
            )
            
            self.logger.info(f"WebSocket server started on ws://{self.host}:{self.port}")
            self.logger.info("Server ready to accept connections...")
            self.logger.info("Press Ctrl+C to stop the server")
            
            # Keep server running
            await server.wait_closed()
            
        except OSError as e:
            if "Address already in use" in str(e):
                self.logger.error(f"Port {self.port} is already in use. Try a different port.")
            else:
                self.logger.error(f"Failed to start server: {e}")
            sys.exit(1)
        except KeyboardInterrupt:
            self.logger.info("Server shutdown requested by user")
        except Exception as e:
            self.logger.error(f"Server error: {e}")
            sys.exit(1)
        finally:
            self.print_final_statistics()
    
    def print_final_statistics(self):
        """Print comprehensive server statistics"""
        metrics = self.get_current_metrics()
        
        self.logger.info("=" * 70)
        self.logger.info("SERVER FINAL STATISTICS")
        self.logger.info("=" * 70)
        self.logger.info(f"Total uptime: {metrics['uptime_seconds']:.2f} seconds")
        self.logger.info(f"Total connections handled: {metrics['total_connections']}")
        self.logger.info(f"Total records processed: {metrics['total_records_received']}")
        self.logger.info(f"Average transmission time: {metrics['avg_transmission_time']:.4f} seconds")
        self.logger.info(f"Average save time: {metrics['avg_save_time']:.4f} seconds")
        self.logger.info(f"Overall throughput: {metrics['throughput_rps']:.2f} records/second")
        self.logger.info(f"Output file: {self.output_file}")
        self.logger.info("=" * 70)


async def main():
    """Main server entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Student Record WebSocket Server")
    parser.add_argument("--host", default="localhost", help="Server host (default: localhost)")
    parser.add_argument("--port", type=int, default=8765, help="Server port (default: 8765)")
    parser.add_argument("--output", default="output.csv", help="Output CSV file (default: output.csv)")
    
    args = parser.parse_args()
    
    server = StudentWebSocketServer(host=args.host, port=args.port, output_file=args.output)
    await server.start_server()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Server failed to start: {e}")
        sys.exit(1)