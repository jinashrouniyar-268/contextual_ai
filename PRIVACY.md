# Privacy Policy

## Data Collection and Use

This plugin connects to Contextual AI's API services to provide reranking and language model capabilities. This privacy policy describes how the plugin handles user data.

### Does this plugin collect and use personal data?

**Yes, this plugin transmits data to third-party services (Contextual AI) that may contain personal information depending on user input.**

### Types of Data Collected and Transmitted

The plugin itself does not directly collect personal data, but it transmits the following types of data to Contextual AI's API services:

#### Type A: Direct Identifiers
- **None directly collected by the plugin**
- However, users may include direct identifiers (such as names, email addresses, phone numbers) in their queries, documents, or messages, which would be transmitted to Contextual AI

#### Type B: Indirect Identifiers
- **API Keys**: Your Contextual AI API key is stored securely in Dify's credential system and used only for authenticating API requests
- **User Input Data**: 
  - Queries and search terms submitted for reranking
  - Documents and text content provided for processing
  - Conversation messages (for LLM model usage)
  - Knowledge source identifiers
  - Model parameters and configuration settings

#### Type C: Combined Data
- **None directly collected by the plugin**
- However, user-provided content may contain information that, when combined with other data, could identify individuals

### How Collected Data is Used

1. **API Authentication**: API keys are used solely for authenticating requests to Contextual AI's API
2. **Service Processing**: 
   - Queries and documents are sent to Contextual AI for reranking operations
   - Messages and knowledge sources are sent to Contextual AI for language model processing
   - All data is processed according to Contextual AI's privacy policy
3. **No Local Storage**: 
   - This plugin does not store any data locally
   - All data is processed by Contextual AI's services
   - The plugin runs in a serverless environment with no local persistence
   - All operations are stateless

### Data Sharing with Third Parties

**Yes, this plugin shares data with third-party services.**

This plugin integrates with **Contextual AI's API** services. All data transmitted through this plugin (queries, documents, messages, API keys) is sent to Contextual AI for processing. 

**Third-Party Service:**
- **Contextual AI** - [Privacy Policy](https://contextual.ai/legal/privacy-policy) | [Terms of Service](https://contextual.ai/legal/terms-of-use)

Your use of this plugin is subject to:
- Contextual AI's Terms of Service
- Contextual AI's Privacy Policy

**Please review Contextual AI's privacy policy to understand how they handle your data.**

### Data Storage and Retention

- **Local Storage**: This plugin does not store any data locally. No files or data are stored on local file systems.
- **Third-Party Storage**: Data storage and retention policies are governed by Contextual AI's privacy policy. Please refer to their documentation for details.

### Security

- API keys are encrypted and stored securely in Dify's credential system
- All API communications use HTTPS encryption
- No sensitive data is logged or cached by the plugin
- All data transmission is encrypted in transit

### User Responsibility

Users are responsible for ensuring that any personal data included in their queries, documents, or messages complies with applicable privacy laws and regulations. The plugin transmits whatever data users provide to Contextual AI's services.
