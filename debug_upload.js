// Simple test script to debug upload functionality
const testUpload = async () => {
    console.log('Testing upload functionality...');
    
    // Test 1: Check if backend is accessible
    try {
        const healthResponse = await fetch('http://localhost:8000/health');
        const healthData = await healthResponse.json();
        console.log('✅ Backend health check:', healthData);
    } catch (error) {
        console.error('❌ Backend not accessible:', error);
        return;
    }
    
    // Test 2: Test text translation
    try {
        const textResponse = await fetch('http://localhost:8000/translate-text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: 'नमस्ते' })
        });
        const textData = await textResponse.json();
        console.log('✅ Text translation test:', textData);
    } catch (error) {
        console.error('❌ Text translation failed:', error);
    }
    
    // Test 3: Test upload endpoint (without file)
    try {
        const formData = new FormData();
        // Create a simple text file
        const blob = new Blob(['नमस्ते'], { type: 'text/plain' });
        formData.append('file', blob, 'test.txt');
        
        const uploadResponse = await fetch('http://localhost:8000/upload', {
            method: 'POST',
            body: formData
        });
        
        if (uploadResponse.ok) {
            const uploadData = await uploadResponse.json();
            console.log('✅ Upload test successful:', uploadData);
        } else {
            console.error('❌ Upload test failed:', uploadResponse.status, uploadResponse.statusText);
        }
    } catch (error) {
        console.error('❌ Upload test error:', error);
    }
};

// Run the test
testUpload();
