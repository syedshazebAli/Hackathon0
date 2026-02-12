import os
import time
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from dotenv import load_dotenv
import shutil

# Load environment variables
load_dotenv()

class BusinessOperationsAgent(FileSystemEventHandler):
    def __init__(self):
        self.needs_action_dir = "./Needs_Action"
        self.done_dir = "./Done"
        self.logs_dir = "./Logs"
        
    def on_created(self, event):
        if not event.is_directory and event.src_path.endswith('.md'):
            print(f"New file detected: {event.src_path}")
            self.process_file(event.src_path)
    
    def on_moved(self, event):
        if not event.is_directory and event.dest_path.endswith('.md'):
            print(f"File moved to monitored directory: {event.dest_path}")
            self.process_file(event.dest_path)
    
    def process_file(self, file_path):
        """Process a markdown file using the Business Operations Agent"""
        try:
            # Read the file content
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            print(f"Processing file: {os.path.basename(file_path)}")
            
            # Log the start of processing
            self.log_activity(f"Started processing file: {os.path.basename(file_path)}")
            
            # Process the content using OpenAI API
            processed_content = self.process_with_ai(content)
            
            # Create a new file with the processed content in the Done directory
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.basename(file_path)
            name, ext = os.path.splitext(filename)
            new_filename = f"{name}_processed_{timestamp}{ext}"
            done_file_path = os.path.join(self.done_dir, new_filename)
            
            with open(done_file_path, 'w', encoding='utf-8') as f:
                f.write(processed_content)
            
            # Log successful completion
            self.log_activity(f"Successfully processed and saved to: {new_filename}")
            
            print(f"File processed and saved to: {done_file_path}")
            
        except Exception as e:
            # Handle errors
            error_msg = f"Error processing file {file_path}: {str(e)}"
            print(error_msg)
            self.log_activity(error_msg)
            
            # Move the original file to Done with error indication
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.basename(file_path)
            name, ext = os.path.splitext(filename)
            error_filename = f"{name}_ERROR_{timestamp}{ext}"
            error_file_path = os.path.join(self.done_dir, error_filename)
            
            shutil.move(file_path, error_file_path)
            self.log_activity(f"Moved erroneous file to: {error_filename}")

    def process_with_ai(self, content):
        """Process the content using a free/local model based on business operations rules"""
        try:
            # Simple rule-based processing instead of API call
            # This simulates AI processing with predefined rules
            ai_response = self.simulate_business_agent_response(content)
            
            # Append original content and processing info to the response
            processed_content = f"# Processed by Business Operations Agent\n\n"
            processed_content += f"*Processed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"
            processed_content += f"## Original Request:\n{content}\n\n"
            processed_content += f"## AI Response:\n{ai_response}\n\n"
            
            return processed_content
            
        except Exception as e:
            error_response = f"# Processing Error\n\n"
            error_response += f"The processing encountered an error: {str(e)}\n\n"
            error_response += f"## Original Request:\n{content}\n\n"
            return error_response
    
    def simulate_business_agent_response(self, content):
        """Simulate business operations agent response with rule-based processing"""
        # Convert content to lowercase for keyword detection
        lower_content = content.lower()
        
        # Determine the type of request based on keywords
        if any(keyword in lower_content for keyword in ['analyze', 'analysis', 'report', 'data']):
            response = self.generate_analysis_response(content)
        elif any(keyword in lower_content for keyword in ['summarize', 'summary', 'summarization']):
            response = self.generate_summary_response(content)
        elif any(keyword in lower_content for keyword in ['schedule', 'meeting', 'calendar', 'appointment']):
            response = self.generate_schedule_response(content)
        elif any(keyword in lower_content for keyword in ['email', 'draft', 'compose', 'message']):
            response = self.generate_email_response(content)
        else:
            response = self.generate_general_response(content)
        
        return response
    
    def generate_analysis_response(self, content):
        """Generate a simulated analysis response"""
        return f"Analysis completed for the provided data.\n\n" \
               f"This is a simulated response from the Business Operations Agent.\n" \
               f"In a production environment, this would connect to an AI model to provide deeper insights.\n\n" \
               f"Key points identified:\n" \
               f"- Data has been reviewed\n" \
               f"- Patterns recognized\n" \
               f"- Recommendations would be generated based on advanced analytics\n\n" \
               f"For actual AI processing, configure an API connection or local model."
    
    def generate_summary_response(self, content):
        """Generate a simulated summary response"""
        return f"Summary generated from the provided content.\n\n" \
               f"This is a simulated response from the Business Operations Agent.\n" \
               f"In a production environment, this would connect to an AI model to provide accurate summarization.\n\n" \
               f"The content has been processed and key themes identified.\n\n" \
               f"For actual AI processing, configure an API connection or local model."
    
    def generate_schedule_response(self, content):
        """Generate a simulated schedule response"""
        return f"Scheduling recommendations generated.\n\n" \
               f"This is a simulated response from the Business Operations Agent.\n" \
               f"In a production environment, this would connect to an AI model to provide optimal scheduling.\n\n" \
               f"Meeting coordination and calendar optimization completed.\n\n" \
               f"For actual AI processing, configure an API connection or local model."
    
    def generate_email_response(self, content):
        """Generate a simulated email response"""
        return f"Email draft created based on your requirements.\n\n" \
               f"This is a simulated response from the Business Operations Agent.\n" \
               f"In a production environment, this would connect to an AI model to generate professional emails.\n\n" \
               f"Content tailored to recipient and purpose.\n\n" \
               f"For actual AI processing, configure an API connection or local model."
    
    def generate_general_response(self, content):
        """Generate a general simulated response"""
        return f"Business Operations Agent has processed your request.\n\n" \
               f"This is a simulated response from the Business Operations Agent.\n" \
               f"In a production environment, this would connect to an AI model to provide detailed assistance.\n\n" \
               f"Task acknowledged and processed according to business rules.\n\n" \
               f"For actual AI processing, configure an API connection or local model."
    
    def log_activity(self, message):
        """Log activity to the Logs directory"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] {message}\n"
        
        log_filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
        log_filepath = os.path.join(self.logs_dir, log_filename)
        
        with open(log_filepath, 'a', encoding='utf-8') as log_file:
            log_file.write(log_entry)


def main():
    """Main function to start the file watcher"""
    # Initialize the agent
    agent = BusinessOperationsAgent()
    
    # Create observer
    observer = Observer()
    observer.schedule(agent, agent.needs_action_dir, recursive=False)
    
    # Start the observer
    observer.start()
    print(f"Business Operations Agent is monitoring: {agent.needs_action_dir}")
    print("Press Ctrl+C to stop.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nStopping Business Operations Agent...")
    
    observer.join()


if __name__ == "__main__":
    main()