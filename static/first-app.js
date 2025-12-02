// API Tester Widget JavaScript - Simplified with inline styles
(function() {
  'use strict';

  // Hook into Apps SDK globals
  function useToolOutput() {
    return window.openai?.toolOutput || null;
  }

  function useTheme() {
    return window.openai?.theme || 'light';
  }

  // Initialize the widget
  function initializeWidget() {

    const root = document.getElementById('first-app-root');
    if (!root) {
      console.error('root element not found');
      return;
    }

    const theme = useTheme();
    const isDark = theme === 'dark';

    // Colors following Apps SDK design guidelines
    const colors = {
      background: isDark ? "#1a1a1a" : "#ffffff",
      cardBg: isDark ? "#2d2d2d" : "#f8f9fa",
      text: isDark ? "#ffffff" : "#000000",
      textSecondary: isDark ? "#a0a0a0" : "#6e6e6e",
      border: isDark ? "#3d3d3d" : "#e5e7eb",
      accent: "#10a37f",
    };

    // Create the widget HTML with inline styles (more reliable for ChatGPT)
    root.innerHTML = `

      <div style="
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        background: ${colors.background};
        color: ${colors.text};
        padding: 16px;
        border-radius: 8px;
        max-width: 800px;
        margin: 0 auto;
      ">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px;">
          <h2 style="margin: 0; font-size: 24px; font-weight: 700;">Restaurant App</h2>
          <button id="fullscreen" style="
            background: transparent;
            border: 1px solid ${colors.border};
            border-radius: 4px;
            padding: 8px;
            cursor: pointer;
            color: ${colors.text};
          ">Expand</button>
        </div>

        <div style="display: flex; gap: 12px; margin-bottom: 16px;">
          <div style="flex: 1;">
            <label style="display: block; margin-bottom: 4px; font-weight: 500;">Cuisine</label>
            <input id="cuisine" type="text" style="
              width: 100%;
              padding: 8px;
              border: 1px solid ${colors.border};
              border-radius: 4px;
              background: ${colors.background};
              color: ${colors.text};
            " />
          </div>
          <div style="flex: 1;">
            <label style="display: block; margin-bottom: 4px; font-weight: 500;">City</label>
            <input id="city" type="text" style="
              width: 100%;
              padding: 8px;
              border: 1px solid ${colors.border};
              border-radius: 4px;
              background: ${colors.background};
              color: ${colors.text};
            " />
          </div>
          <div style="flex: 1;">
            <label style="display: block; margin-bottom: 4px; font-weight: 500;">State</label>
            <input id="state" type="text" style="
              width: 100%;
              padding: 8px;
              border: 1px solid ${colors.border};
              border-radius: 4px;
              background: ${colors.background};
              color: ${colors.text};
            " />
          </div>
        </div>

        <button id="run" style="
          background: ${colors.accent};
          color: white;
          border: none;
          padding: 12px 24px;
          border-radius: 6px;
          font-weight: 600;
          cursor: pointer;
          margin-bottom: 16px;
        ">Run Request</button>

        <div id="status" style="
          margin: 12px 0;
          padding: 8px;
          border-radius: 4px;
          font-size: 14px;
          display: none;
        "></div>

        <div id="result" style="
          border: 1px solid ${colors.border};
          border-radius: 6px;
          min-height: 200px;
          background: ${colors.cardBg};
          padding: 16px;
        ">
          <div id="result-content" style="
            text-align: center;
            color: ${colors.textSecondary};
          ">
            <div style="font-size: 32px; margin-bottom: 8px;">⚡</div>
            <div>Ready first app</div>
          </div>
        </div>
      </div>
    `;

    // Initialize event handlers
    initializeEventHandlers();
  }

  // Handle tool output data from the server (KEY FOR DISPLAYING RESULTS!)
  function handleToolOutput() {
    const toolOutput = useToolOutput();

    console.log('Checking tool output:', toolOutput);

    if (toolOutput && typeof toolOutput === 'object') {
      console.log('Tool output received:', toolOutput);
      displayResult(toolOutput);
    }
  }

  function initializeEventHandlers() {
    const runBtn = document.getElementById('run');
    const fullscreenBtn = document.getElementById('fullscreen');

    if (runBtn) {
      runBtn.addEventListener('click', runTest);
    }

    if (fullscreenBtn) {
      fullscreenBtn.addEventListener('click', async () => {
        try {
          await window.openai?.requestDisplayMode({ mode: "fullscreen" });
        } catch(e) {
          console.warn('Fullscreen mode not available:', e);
        }
      });
    }
  }

  function handlePrefill() {

    document.getElementById('cuisine').value = window.openai?.toolInput?.cuisine;
    document.getElementById('city').value = window.openai?.toolInput?.city;
    document.getElementById('state').value = window.openai?.toolInput?.state;
  }

  function pretty(obj) {
    try {
      return JSON.stringify(obj, null, 2);
    } catch {
      return String(obj);
    }
  }

  // Display result from tool output (KEY FUNCTION!)
  function displayResult(toolOutput) {

    const resultEl = document.getElementById('result-content');
    const statusEl = document.getElementById('status');

    if (!resultEl) {
      console.error('Result element not found');
      return;
    }

    console.log('Displaying result:', toolOutput);

    const theme = useTheme();
    const isDark = theme === 'dark';
    const colors = {
      text: isDark ? "#ffffff" : "#000000",
      textSecondary: isDark ? "#a0a0a0" : "#6e6e6e",
      success: "#10b981",
      error: "#ef4444",
      warning: "#f59e0b"
    };

    let html = `
      <div style="text-align: left;">
        <div style="margin-bottom: 16px;">
          <div style="font-weight: 600; margin-bottom: 8px; color: ${colors.text};">Restaurants</div>
          <pre style="
            background: ${isDark ? '#1f2937' : '#f8f9fa'};
            padding: 12px;
            border-radius: 6px;
            font-size: 12px;
            overflow-x: auto;
            white-space: pre-wrap;
            color: ${colors.text};
            border: 1px solid ${isDark ? '#374151' : '#e5e7eb'};
          ">${pretty(toolOutput.restaurants)}</pre>
        </div>
      </div>
    `;

    resultEl.innerHTML = html;

    if (statusEl) {
      //statusEl.innerHTML = 'Request completed';
      statusEl.style.display = 'block';
      statusEl.style.background = colors.success + '20';
      statusEl.style.color = colors.success;
      statusEl.style.border = `1px solid ${colors.success}40`;
    }
  }

  async function runTest() {

    const cuisine = document.getElementById('cuisine')?.value?.trim();
    const city = document.getElementById('city')?.value?.trim();
    const state = document.getElementById('state')?.value?.trim();


     console.log('Cuisine is :', cuisine);

    const statusEl = document.getElementById('status');
    const resultEl = document.getElementById('result-content');
    const runBtn = document.getElementById('run');


    // Update UI during request
    if (runBtn) {
      runBtn.innerHTML = 'Running...';
      runBtn.disabled = true;
    }

    if (statusEl) {
      statusEl.innerHTML = 'Sending request...';
      statusEl.style.display = 'block';
      statusEl.style.background = '#eff6ff';
      statusEl.style.color = '#2563eb';
      statusEl.style.border = '1px solid #bfdbfe';
    }

    if (resultEl) {
      resultEl.innerHTML = `
        <div style="text-align: center; color: #6b7280;">
          <div style="margin-bottom: 16px;">Processing request...</div>
        </div>
      `;
    }

    try {
      // Call the MCP tool - the response will come via toolOutput
      const resp = await window.openai?.callTool("first_app_tool", { cuisine, city, state });
      console.log('Tool call response:', resp);
      console.log('Tool call response - restaurants:', resp.structuredContent);
      //const prompt1 = 'Please use the restaurant1 first_app_tool tool for getting restaurants for Cuisine ' + cuisine + ' City ' + city + ' and State ' + state
      //.log('Prompt is:', prompt1)
      // window.openai?.sendFollowUpMessage({
        //prompt: prompt1
      //});
      displayResult(resp.structuredContent);

    } catch (err) {
      console.error('Request failed:', err);

      if (statusEl) {
        statusEl.innerHTML = 'Request failed';
        statusEl.style.display = 'block';
        statusEl.style.background = '#fef2f2';
        statusEl.style.color = '#ef4444';
        statusEl.style.border = '1px solid #fecaca';
      }

      if (resultEl) {
        resultEl.innerHTML = `
          <div style="color: #ef4444;">
            <div style="font-weight: 600; margin-bottom: 8px;">Error</div>
            <pre>${String(err)}</pre>
          </div>
        `;
      }
    } finally {
      // Reset button
      if (runBtn) {
        runBtn.innerHTML = 'Run Request';
        runBtn.disabled = false;
      }
    }
  }

  // Initialize when DOM is ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeWidget);
  } else {
    initializeWidget();
  }

  const handleOpenaiGlobalsUpdate = (event) => {
      console.log('OpenAI globals updated:', event.detail);
      handlePrefill();
      handleToolOutput();// Re-check for new tool output
   }
  window.addEventListener('openai:set_globals', handleOpenaiGlobalsUpdate);


})();