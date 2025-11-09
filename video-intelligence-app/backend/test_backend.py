"""
Simple test script to verify backend components
"""
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")

    try:
        from agents.base_agent import BaseAgent
        print("✓ BaseAgent imported")

        from agents.transcription_agent import TranscriptionAgent
        print("✓ TranscriptionAgent imported")

        from agents.vision_agent import VisionAgent
        print("✓ VisionAgent imported")

        from agents.generation_agent import GenerationAgent
        print("✓ GenerationAgent imported")

        from agents.artifact_agent import ArtifactAgent
        print("✓ ArtifactAgent imported")

        from agents.orchestrator import AgentOrchestrator
        print("✓ AgentOrchestrator imported")

        from storage.database import Database
        print("✓ Database imported")

        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        return False


def test_database():
    """Test database initialization"""
    print("\nTesting database...")

    try:
        from storage.database import Database

        db = Database("storage/test.db")
        print("✓ Database initialized")

        # Test session creation
        session_id = "test_session_123"
        db.create_session(session_id, "test_user", "test_video", "test.mp4")
        print("✓ Session created")

        # Test message adding
        db.add_message("msg_1", session_id, "user", "Test message")
        print("✓ Message added")

        # Test retrieval
        messages = db.get_chat_history(session_id)
        print(f"✓ Retrieved {len(messages)} messages")

        # Cleanup
        os.remove("storage/test.db")
        print("✓ Database test completed")

        return True
    except Exception as e:
        print(f"✗ Database test failed: {e}")
        return False


def test_orchestrator():
    """Test agent orchestrator"""
    print("\nTesting orchestrator...")

    try:
        from agents.orchestrator import AgentOrchestrator

        orchestrator = AgentOrchestrator()
        print(f"✓ Orchestrator initialized with {len(orchestrator.agents)} agents")

        # Test query routing
        query = "Summarize this video"
        result = orchestrator.route_query(query, "test_session", None)
        print(f"✓ Query routed to: {result.get('agent_name', 'Unknown')}")

        # Test agent status
        status = orchestrator.get_agent_status()
        print(f"✓ Agent status retrieved: {status['total_agents']} agents")

        return True
    except Exception as e:
        print(f"✗ Orchestrator test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_agents():
    """Test individual agents"""
    print("\nTesting individual agents...")

    try:
        from agents.generation_agent import GenerationAgent

        gen_agent = GenerationAgent()
        print("✓ Generation agent initialized")

        # Test can_handle
        confidence = gen_agent.can_handle("Summarize this video")
        print(f"✓ Confidence score: {confidence}")

        # Test processing
        result = gen_agent.process({
            "task": "summarize",
            "transcription": "This is a test transcription.",
            "visual_data": {"detected_objects": ["person", "laptop"]},
            "context": "Test context"
        })
        print(f"✓ Processing result: {result['success']}")

        return True
    except Exception as e:
        print(f"✗ Agent test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    print("=" * 60)
    print("Video Intelligence Backend Test Suite")
    print("=" * 60)

    # Create storage directory
    os.makedirs("storage", exist_ok=True)

    results = []

    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Database", test_database()))
    results.append(("Agents", test_agents()))
    results.append(("Orchestrator", test_orchestrator()))

    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)

    for name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{name:20} {status}")

    all_passed = all(result[1] for result in results)

    print("\n" + "=" * 60)
    if all_passed:
        print("✓ All tests passed!")
        print("\nBackend is ready to use.")
        print("Run: python main.py")
    else:
        print("✗ Some tests failed")
        print("\nPlease check the errors above and ensure all dependencies are installed.")
        print("Run: pip install -r requirements.txt")
    print("=" * 60)

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
