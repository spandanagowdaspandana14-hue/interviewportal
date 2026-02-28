"""
AI Assistant Logic with intelligent responses.
"""

class AIAssistant:
    """AI Assistant with predefined intelligent responses for interview preparation."""
    
    @staticmethod
    def get_response(message):
        """Generate intelligent response based on user message."""
        message_lower = message.lower()
        
        # Python-related questions
        if 'python' in message_lower:
            return """
            <strong>Python Interview Preparation Guide</strong><br><br>
            <strong>Common Python Questions:</strong><br>
            1. What are the key differences between Python 2 and Python 3?<br>
            2. Explain the concept of decorators in Python.<br>
            3. What is the difference between a list and a tuple?<br>
            4. How does garbage collection work in Python?<br>
            5. What are lambda functions and when should you use them?<br>
            6. Explain list comprehensions and their advantages.<br>
            7. What is the difference between deep copy and shallow copy?<br>
            8. How do you handle exceptions in Python?<br><br>
            
            <strong>Tips:</strong><br>
            - Be ready to write code on the fly<br>
            - Know the Python standard library well<br>
            - Understand OOP concepts thoroughly<br>
            - Practice algorithm problems on LeetCode or HackerRank<br>
            - Know about Django or Flask if applying for web development roles
            """
        
        # HR interview questions
        elif 'hr' in message_lower:
            return """
            <strong>HR Interview Tips & Common Questions</strong><br><br>
            <strong>Common HR Questions:</strong><br>
            1. Tell me about yourself.<br>
            2. Why do you want to join our company?<br>
            3. What are your strengths and weaknesses?<br>
            4. Describe a challenging situation you overcame.<br>
            5. Where do you see yourself in 5 years?<br>
            6. Why are you leaving your current job?<br>
            7. What are your salary expectations?<br>
            8. How do you handle conflicts with team members?<br><br>
            
            <strong>Pro Tips:</strong><br>
            - Research the company thoroughly before the interview<br>
            - Use the STAR method (Situation, Task, Action, Result)<br>
            - Maintain good body language and eye contact<br>
            - Ask thoughtful questions about the role and company<br>
            - Follow up with a thank you email after the interview<br>
            - Be honest but positive, especially about weaknesses
            """
        
        # Google-specific questions
        elif 'google' in message_lower:
            return """
            <strong>Google Interview Preparation</strong><br><br>
            <strong>About Google:</strong><br>
            Google is known for asking challenging algorithmic and system design questions. They focus on problem-solving ability, coding skills, and communication.<br><br>
            
            <strong>Interview Process:</strong><br>
            1. Phone screening (1-2 rounds)<br>
            2. On-site interviews (4-5 rounds)<br>
            3. System design (for senior roles)<br>
            4. HR/Lunch round<br><br>
            
            <strong>Preparation Tips:**<br>
            - Master data structures and algorithms<br>
            - Practice hard problems on LeetCode (Medium to Hard)<br>
            - Study system design patterns<br>
            - Know their products and culture<br>
            - Practice mock interviews<br>
            - Be clear and concise in your explanations
            """
        
        # Amazon-specific questions
        elif 'amazon' in message_lower:
            return """
            <strong>Amazon Interview Preparation</strong><br><br>
            <strong>Leadership Principles at Amazon:</strong><br>
            Amazon follows 14 leadership principles that are core to their hiring. They ask behavioral questions to assess these principles.<br><br>
            
            <strong>Key Principles to Know:</strong><br>
            - Customer Obsession<br>
            - Ownership<br>
            - Invent and Simplify<br>
            - Think Big<br>
            - Bias for Action<br>
            - Frugality<br>
            - Earn Trust<br>
            - Dive Deep<br><br>
            
            <strong>Interview Structure:</strong><br>
            - Phone screening<br>
            - Technical rounds (coding + system design)<br>
            - Leadership principle assessments<br>
            - Bar raiser round<br><br>
            
            <strong>Tips:</strong><br>
            - Use the STAR method for behavioral questions<br>
            - Be specific with examples<br>
            - Demonstrate ownership and bias for action<br>
            - Know the company's services and leadership principles
            """
        
        # Facebook/Meta questions
        elif 'facebook' in message_lower or 'meta' in message_lower:
            return """
            <strong>Meta (Facebook) Interview Preparation</strong><br><br>
            <strong>About Meta:</strong><br>
            Meta interviews focus on coding ability, system design, and cultural fit. They value innovation and rapid problem-solving.<br><br>
            
            <strong>Interview Rounds:</strong><br>
            1. Recruiter screen<br>
            2. Technical screen (1-2 rounds)<br>
            3. Onsite (4-5 hours)<br>
            4. Behavioral questions throughout<br><br>
            
            <strong>Focus Areas:</strong><br>
            - Data structures and algorithms (LeetCode Medium-Hard)<br>
            - System design and scalability<br>
            - Product sense and creativity<br>
            - Behavioral competencies<br><br>
            
            <strong>Tips:</strong><br>
            - Practice writing clean, optimal code<br>
            - Know caching strategies<br>
            - Understand database designs<br>
            - Be ready to discuss your projects confidently
            """
        
        # Microsoft questions
        elif 'microsoft' in message_lower:
            return """
            <strong>Microsoft Interview Preparation</strong><br><br>
            <strong>About Microsoft:</strong><br>
            Microsoft values problem-solving skills, technical depth, and the ability to work on impactful products like Azure, Office 365, and Xbox.<br><br>
            
            <strong>Interview Process:</strong><br>
            1. Phone screen<br>
            2. Technical interviews (2-3 rounds)<br>
            3. System design<br>
            4. Behavioral discussion<br><br>
            
            <strong>Key Skills Tested:</strong><br>
            - Strong coding fundamentals<br>
            - Algorithm optimization<br>
            - System architecture knowledge<br>
            - Problem decomposition<br><br>
            
            <strong>Preparation Tips:**<br>
            - Focus on medium to hard LeetCode problems<br>
            - Know cloud concepts (Azure)<br>
            - Practice explaining your thought process<br>
            - Research their product teams
            """
        
        # General interview tips
        elif 'interview' in message_lower or 'preparation' in message_lower or 'tips' in message_lower:
            return """
            <strong>General Interview Preparation Guide</strong><br><br>
            <strong>Before the Interview:</strong><br>
            1. Research the company thoroughly<br>
            2. Know the job description<br>
            3. Prepare examples from your experience<br>
            4. Mock interview practice<br>
            5. Get good sleep the night before<br><br>
            
            <strong>During the Interview:</strong><br>
            1. Dress professionally<br>
            2. Arrive early (or join 5 mins early for virtual)<br>
            3. Make eye contact and smile<br>
            4. Ask clarifying questions<br>
            5. Think aloud while solving problems<br>
            6. Don't interrupt the interviewer<br><br>
            
            <strong>After the Interview:</strong><br>
            1. Send a thank you email within 24 hours<br>
            2. Reiterate your interest in the role<br>
            3. Highlight key points from the discussion<br>
            4. Be patient for follow-up<br><br>
            
            <strong>Key Success Factors:**<br>
            - Communication skills<br>
            - Problem-solving ability<br>
            - Technical knowledge<br>
            - Cultural fit<br>
            - Enthusiasm and genuine interest
            """
        
        # Data structures and algorithms
        elif 'data structure' in message_lower or 'algorithm' in message_lower or 'dsa' in message_lower:
            return """
            <strong>Data Structures & Algorithms Roadmap</strong><br><br>
            <strong>Essential Data Structures:</strong><br>
            1. Arrays and Strings<br>
            2. Linked Lists<br>
            3. Stacks and Queues<br>
            4. Trees (Binary, BST, AVL)<br>
            5. Graphs<br>
            6. Hash Tables/Maps<br>
            7. Heaps<br>
            8. Tries<br><br>
            
            <strong>Important Algorithms:</strong><br>
            1. Sorting (Quick, Merge, Heap)<br>
            2. Searching (Binary Search)<br>
            3. Dynamic Programming<br>
            4. Graph Traversal (DFS, BFS)<br>
            5. Greedy Algorithms<br>
            6. Divide and Conquer<br><br>
            
            <strong>Study Plan:</strong><br>
            - Week 1-2: Basic data structures<br>
            - Week 3-4: Intermediate DSA<br>
            - Week 5-6: Advanced topics<br>
            - Week 7-8: Practice problems<br>
            - Ongoing: Mock interviews and problem solving<br><br>
            
            <strong>Resources:**<br>
            - LeetCode, HackerRank, CodeSignal<br>
            - GeeksforGeeks tutorials<br>
            - YouTube channels like William Fiset
            """
        
        # System design
        elif 'system design' in message_lower or 'scalability' in message_lower:
            return """
            <strong>System Design Interview Guide</strong><br><br>
            <strong>Key Concepts:</strong><br>
            1. Scalability: Horizontal vs Vertical scaling<br>
            2. Load Balancing<br>
            3. Caching strategies (Redis, Memcached)<br>
            4. Database design and sharding<br>
            5. Microservices architecture<br>
            6. Message queues (Kafka, RabbitMQ)<br>
            7. CDNs and edge computing<br><br>
            
            <strong>Common System Design Questions:</strong><br>
            - Design a URL shortener (bit.ly)<br>
            - Design Instagram or Twitter<br>
            - Design an e-commerce platform<br>
            - Design a real-time chat application<br>
            - Design a distributed cache<br><br>
            
            <strong>Interview Approach:**<br>
            1. Clarify requirements (Functional & Non-functional)<br>
            2. Estimate capacity and traffic<br>
            3. Design the system architecture<br>
            4. Identify bottlenecks and optimize<br>
            5. Discuss trade-offs<br><br>
            
            <strong>Resources:**<br>
            - Designing Data-Intensive Applications book<br>
            - SystemsExpert on AlgoExpert<br>
            - YouTube channels: Techdummies, Jackson Gabbard
            """
        
        # JavaScript specific
        elif 'javascript' in message_lower or 'js' in message_lower:
            return """
            <strong>JavaScript Interview Preparation</strong><br><br>
            <strong>Core Concepts:</strong><br>
            1. Closures and Scope<br>
            2. Hoisting<br>
            3. Event Loop and Callbacks<br>
            4. Promises and Async/Await<br>
            5. Prototypes and Inheritance<br>
            6. this keyword<br>
            7. DOM Manipulation<br><br>
            
            <strong>Common Interview Questions:</strong><br>
            1. What's the difference between let, const, and var?<br>
            2. Explain event bubbling and capturing<br>
            3. What are higher-order functions?<br>
            4. Difference between == and ===<br>
            5. How do you debounce a function?<br>
            6. Explain the event loop<br><br>
            
            <strong>Frontend Framework Knowledge:**<br>
            - React: Hooks, State management, Lifecycle<br>
            - Vue: Reactivity, Components, Props<br>
            - Angular: Services, RxJS, Dependency Injection<br><br>
            
            <strong>Practice Resources:**<br>
            - LeetCode (Medium problems)<br>
            - JavaScript30 course<br>
            - Frontend Masters
            """
        
        # SQL and databases
        elif 'sql' in message_lower or 'database' in message_lower:
            return """
            <strong>SQL & Database Interview Guide</strong><br><br>
            <strong>Core SQL Concepts:</strong><br>
            1. SELECT, WHERE, JOIN, GROUP BY, ORDER BY<br>
            2. INNER, LEFT, RIGHT, FULL OUTER joins<br>
            3. Subqueries and CTEs<br>
            4. Indexes and query optimization<br>
            5. Transactions and ACID properties<br>
            6. Normalization (1NF, 2NF, 3NF)<br><br>
            
            <strong>Common Scenarios:</strong><br>
            - Find top N records<br>
            - Duplicate detection<br>
            - Running totals<br>
            - Window functions<br>
            - Data aggregation<br><br>
            
            <strong>NoSQL vs SQL:</strong><br>
            - SQL: Structured data, complex queries, ACID<br>
            - NoSQL: Flexible schema, horizontal scalability<br>
            - When to use each<br><br>
            
            <strong>Practice:**<br>
            - LeetCode SQL section<br>
            - HackerRank SQL challenges<br>
            - Mode Analytics SQL tutorial<br>
            - Write complex queries regularly
            """
        
        # Remote work and salary questions
        elif 'salary' in message_lower or 'compensation' in message_lower or 'remote' in message_lower:
            return """
            <strong>Negotiation & Work Environment Tips</strong><br><br>
            <strong>Salary Negotiation:**<br>
            1. Research the market rate using Glassdoor, Levels.fyi<br>
            2. Know your worth based on experience and skills<br>
            3. Focus on value you'll bring<br>
            4. Don't reveal current salary<br>
            5. Counter offer thoughtfully<br>
            6. Consider total compensation (bonus, stocks, benefits)<br>
            7. Getting multiple offers gives you leverage<br><br>
            
            <strong>Questions to Ask:**<br>
            - What is the role's impact on the team?<br>
            - What are growth opportunities?<br>
            - What's the work-life balance like?<br>
            - Are there remote work options?<br>
            - What's the team structure?<br><br>
            
            <strong>Remote Work Considerations:</strong><br>
            - Communication tools and practices<br>
            - Timezone differences<br>
            - Work-life balance boundaries<br>
            - Team collaboration and culture<br>
            - Career growth opportunities<br><br>
            
            <strong>Key Points:**<br>
            - Don't rush into accepting an offer<br>
            - Negotiate before signing the offer letter<br>
            - Ask about reevaluation timelines<br>
            - Consider long-term career impact
            """
        
        # Default helpful response
        else:
            return """
            <strong>How can I help you prepare for interviews?</strong><br><br>
            I can help you with:<br>
            • <strong>Company-specific prep:</strong> Ask about Google, Amazon, Microsoft, Meta, Facebook, Adobe, etc.<br>
            • <strong>Technical topics:</strong> Python, JavaScript, Data Structures, Algorithms, System Design, SQL<br>
            • <strong>HR interview tips:</strong> Common questions and answers<br>
            • <strong>General preparation:</strong> Interview strategies and tips<br>
            • <strong>Salary negotiation:</strong> How to negotiate your compensation<br><br>
            
            <strong>Example questions you can ask me:</strong><br>
            • "Tell me about Python interview questions"<br>
            • "What are HR interview tips?"<br>
            • "How do I prepare for Google?"<br>
            • "Help me with system design"<br>
            • "Data structures and algorithms roadmap"<br><br>
            
            <strong>Remember:</strong> The best preparation involves:<br>
            1. Understanding core concepts deeply<br>
            2. Regular practice with problems<br>
            3. Mock interviews<br>
            4. Direct company research<br>
            5. Building real projects
            """
