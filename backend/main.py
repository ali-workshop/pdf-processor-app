import os
import sys
from pathlib import Path
from pdf_processor import PDFProcessor, ProcessingMode

def test_all_modes():
    """Test all three processing modes"""
    
    # Initialize processor
    processor = PDFProcessor()
    
    # Test PDF path - replace with your actual PDF
    test_pdf_path = r"C:\Users\ORIENT TECH\Downloads\Ideas\Extractor_logic\CV_ALI_ALI_ML.pdf"
    
    if not os.path.exists(test_pdf_path):
        print(f"❌ Test PDF not found at: {test_pdf_path}")
        return
    
    print("🚀 Testing PDFProcessor with all modes...")
    print(f"📄 Using PDF: {os.path.basename(test_pdf_path)}")
    print("=" * 80)
    
    # Test each mode
    modes = [
        (ProcessingMode.FAST, "Fast Mode (pdfplumber)"),
        (ProcessingMode.RICH, "Rich Mode (markitdown)"), 
        (ProcessingMode.PRO, "Pro Mode (agentic-doc)")
    ]
    
    for mode, mode_name in modes:
        print(f"\n🎯 Testing {mode_name}...")
        print("-" * 50)
        
        try:
            # Test with auto_detect=False to force the specific mode
            result = processor.process_pdf(test_pdf_path, mode, auto_detect=False)
            
            if result.get("success"):
                print(f"✅ {mode_name}: SUCCESS")
                print(f"   Pages: {result.get('total_pages', 'N/A')}")
                print(f"   Method: {result.get('method', 'N/A')}")
                print(f"   Output File: {result.get('markdown_file', 'N/A')}")
                
                # Check if markdown file was created
                if result.get("markdown_file") and os.path.exists(result["markdown_file"]):
                    file_size = os.path.getsize(result["markdown_file"])
                    print(f"   File Size: {file_size} bytes")
                else:
                    print("   ❌ Markdown file not created")
                    
            else:
                print(f"❌ {mode_name}: FAILED")
                print(f"   Error: {result.get('error', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ {mode_name}: EXCEPTION - {str(e)}")

def test_auto_detection():
    """Test auto-detection feature"""
    
    processor = PDFProcessor()
    test_pdf_path = r"C:\Users\ORIENT TECH\Downloads\Ideas\Extractor_logic\CV_ALI_ALI_ML.pdf"
    
    if not os.path.exists(test_pdf_path):
        print("❌ Test PDF not found for auto-detection test")
        return
    
    print(f"\n🔍 Testing Auto-Detection...")
    print("-" * 50)
    
    try:
        # Test PDF type detection
        pdf_type = processor.detect_pdf_type(test_pdf_path)
        print(f"📊 Detected PDF Type: {pdf_type}")
        
        # Test each mode with auto_detect=True
        modes = [ProcessingMode.FAST, ProcessingMode.RICH, ProcessingMode.PRO]
        
        for mode in modes:
            print(f"\n   Testing {mode.value} mode with auto_detect=True...")
            result = processor.process_pdf(test_pdf_path, mode, auto_detect=True)
            
            if result.get("success"):
                print(f"   ✅ {mode.value}: Success with auto-detection")
            else:
                print(f"   ❌ {mode.value}: Failed - {result.get('error', 'Unknown error')}")
                
    except Exception as e:
        print(f"❌ Auto-detection test failed: {str(e)}")

def test_file_operations():
    """Test file operations and output generation"""
    
    processor = PDFProcessor()
    test_pdf_path = r"C:\Users\ORIENT TECH\Downloads\Ideas\Extractor_logic\CV_ALI_ALI_ML.pdf"
    
    if not os.path.exists(test_pdf_path):
        print("❌ Test PDF not found for file operations test")
        return
    
    print(f"\n💾 Testing File Operations...")
    print("-" * 50)
    
    # Test markdown saving
    test_content = "# Test Content\n\nThis is a test markdown content."
    test_output_path = "outputs/test_output.md"
    
    try:
        # Clean up if test file exists
        if os.path.exists(test_output_path):
            os.remove(test_output_path)
            
        # Test saving markdown
        success = processor.save_markdown_output(test_content, test_output_path, ProcessingMode.FAST)
        
        if success and os.path.exists(test_output_path):
            print("✅ Markdown file saving: SUCCESS")
            file_size = os.path.getsize(test_output_path)
            print(f"   Test file created: {test_output_path}")
            print(f"   File size: {file_size} bytes")
            
            # Clean up test file
            os.remove(test_output_path)
            print("   Test file cleaned up")
        else:
            print("❌ Markdown file saving: FAILED")
            
    except Exception as e:
        print(f"❌ File operations test failed: {str(e)}")

def test_invalid_file():
    """Test error handling with invalid file"""
    
    processor = PDFProcessor()
    invalid_pdf_path = "non_existent_file.pdf"
    
    print(f"\n⚠️  Testing Error Handling...")
    print("-" * 50)
    
    # Test with non-existent file
    result = processor.process_pdf(invalid_pdf_path, ProcessingMode.FAST)
    
    if not result.get("success"):
        print("✅ Error handling: SUCCESS (Correctly detected invalid file)")
        print(f"   Error message: {result.get('error')}")
    else:
        print("❌ Error handling: FAILED (Should have detected invalid file)")

def list_generated_files():
    """List all generated markdown files"""
    
    print(f"\n📁 Generated Output Files:")
    print("-" * 50)
    
    output_dir = Path("outputs")
    if output_dir.exists():
        md_files = list(output_dir.glob("*.md"))
        
        if md_files:
            for file_path in md_files:
                file_size = file_path.stat().st_size
                print(f"   📄 {file_path.name} ({file_size} bytes)")
        else:
            print("   No markdown files found in outputs directory")
    else:
        print("   Outputs directory does not exist")

def main():
    """Run all tests"""
    
    print("🧪 Comprehensive PDFProcessor Test Suite")
    print("=" * 80)
    
    # Ensure outputs directory exists
    Path("outputs").mkdir(exist_ok=True)
    
    # Run all tests
    test_all_modes()
    test_auto_detection() 
    test_file_operations()
    test_invalid_file()
    list_generated_files()
    
    print("\n" + "=" * 80)
    print("🎉 All tests completed!")

if __name__ == "__main__":
    main()
