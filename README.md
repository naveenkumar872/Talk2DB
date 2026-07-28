# Talk2DB - Natural Language to SQL Query Application

A full-stack web application that converts natural language questions into SQL queries using AI, designed for querying supermarket database systems.

## 🎯 Features

- **Natural Language Processing**: Convert plain English questions to SQL queries using Google Gemini AI
- **Multi-Database Support**: Works with both MySQL and Snowflake databases
- **Interactive Chat Interface**: User-friendly chat-based query interface
- **Conversation History**: Save and retrieve past conversations organized by weeks
- **Data Visualization**: Generate charts (bar, pie, line, scatter) from query results using PandasAI
- **Authentication**: User signup and login with MongoDB
- **Smart Query Execution**: Row-limited queries with validation
- **Persistent Storage**: SQLite for conversation management

## 🛠️ Technology Stack

### Backend
- **Python 3.x**
- **Flask** - Web framework
- **Google Generative AI (Gemini)** - AI-powered SQL generation
- **PandasAI** - Smart data analysis and visualization
- **MongoDB** - User authentication
- **MySQL/Snowflake** - Database connectivity
- **SQLite** - Conversation storage

### Frontend
- **React.js** - UI framework
- **Vite** - Build tool
- **CSS3** - Styling

## 📁 Project Structure

```
Talk2DB/
├── application/
│   ├── backend5.py          # Main backend (MySQL + Gemini)
│   ├── backend4.py           # Backend (MySQL integration)
│   ├── backend3.py           # Backend (Snowflake variant)
│   ├── backend2.py           # Backend (Snowflake variant)
│   ├── backend1.py           # Backend (Snowflake + OpenAI)
│   ├── app.py                # Application entry point
│   ├── vector_store/         # ChromaDB vector storage
│   └── vector_store_backups/ # Database backups
├── Talk2Db/                  # Frontend React application
│   ├── src/
│   │   ├── Components/
│   │   │   ├── ChatArea/    # Chat interface components
│   │   │   ├── Login/       # Authentication components
│   │   │   └── SideNav/     # Navigation sidebar
│   │   ├── Pages/           # Application pages
│   │   └── Services/        # API services
│   ├── public/              # Static assets
│   └── vite.config.js       # Vite configuration
├── cache/                    # Application cache
├── exports/charts/           # Generated chart exports
├── requirements.txt          # Python dependencies
└── .env.sample              # Environment variables template
```

## 🚀 Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL or Snowflake database
- MongoDB
- Google Gemini API key

### Backend Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd Talk2DB
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
   
   Copy `.env.sample` to `.env` and fill in your credentials:
```env
# MongoDB Configuration
MONGO_URI=mongodb://localhost:27017/

# Google API Keys
GOOGLE_API_KEY=your_google_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here

# OpenAI API Key
OPEN_API_KEY=your_openai_api_key_here

# MySQL Database Configuration
MYSQL_HOST=localhost
MYSQL_USER=your_mysql_username
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=your_database_name
```

5. **Run the backend**
```bash
python application/backend5.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd Talk2Db
```

2. **Install Node dependencies**
```bash
npm install
```

3. **Run the development server**
```bash
npm run dev
```

The frontend will run on `http://localhost:5173` (or the port shown in terminal)

## 📊 Database Schema

The application is designed for a supermarket sales database with the following main tables:
- **PRODUCT** - Product information
- **PRODUCTSALE** - Sales transactions
- **CUSTOMER** - Customer details
- **SUPPLIER** - Supplier information
- **PURCHASE** - Purchase orders
- **BATCH** - Product batches
- And many more...

## 🔌 API Endpoints

### Authentication
- `POST /signup` - User registration
- `POST /login` - User login

### Conversation Management
- `POST /start_conversation` - Create new conversation
- `GET /conversation_history?weeks=5` - Get conversation history
- `GET /conversation/<id>` - Get specific conversation
- `POST /clear_conversation` - Delete conversation

### Query Operations
- `POST /generate_sql` - Generate SQL from natural language
- `POST /execute_query` - Execute SQL query
- `POST /generate_chart` - Generate data visualization

## 💡 Usage Examples

### Natural Language Queries

**Example 1: Basic Query**
```
User: "Show me top 10 products by sales"
AI: SELECT PRODUCTNAME, SUM(QUANTITY) as TOTAL_SALES 
    FROM PRODUCTSALE 
    JOIN PRODUCT ON PRODUCTSALE.PRODUCTCODE = PRODUCT.PRODUCTCODE 
    GROUP BY PRODUCTNAME 
    ORDER BY TOTAL_SALES DESC 
    LIMIT 10;
```

**Example 2: Complex Query**
```
User: "What was the total revenue per month in 2024?"
AI: SELECT 
      MONTH(BILLDATE) as MONTH,
      SUM(NETAMOUNT) as TOTAL_REVENUE
    FROM PRODUCTSALE
    WHERE YEAR(BILLDATE) = 2024
    GROUP BY MONTH(BILLDATE)
    ORDER BY MONTH;
```

### Chart Generation
After executing a query, you can generate visualizations:
- Bar charts
- Pie charts
- Line charts
- Scatter plots
- Histograms

## 🔐 Security Features

- Password hashing with Werkzeug
- SQL injection prevention
- Query validation
- Schema-restricted queries
- Environment variable protection
- CORS configuration

## 🎨 UI Components

### Chat Area
- Message display
- Query input
- SQL query display
- Result tables
- Chart visualization

### Side Navigation
- Conversation history
- Week-based grouping
- Quick access to past queries

### Login/Signup
- Secure authentication
- Form validation
- Session management

## 🧪 Testing

Run the test suite:
```bash
python test_vector_store.py
```

## 📦 Dependencies

### Python Packages
```
openai==0.28.0
Flask==3.1.0
langchain-community==0.3.18
chromadb==0.4.22
sentence-transformers==2.5.1
python-dotenv==1.0.1
flask-cors==4.0.0
matplotlib==3.8.3
google-generativeai==0.3.2
snowflake-connector-python==3.7.0
pandasai==2.0.25
pymysql
certifi
```

### Node Packages
See `Talk2Db/package.json` for frontend dependencies

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

Your team/organization name

## 🐛 Known Issues

- Large result sets (>50 rows) cannot be displayed in certain chart types
- PandasAI quota limitations may affect chart generation
- Fallback chart generator used when AI quota exceeded

## 🔮 Future Enhancements

- [ ] Support for PostgreSQL
- [ ] Advanced analytics dashboard
- [ ] Query optimization suggestions
- [ ] Export results to CSV/Excel
- [ ] Multi-language support
- [ ] Voice input for queries
- [ ] Real-time collaboration

## 📞 Support

For issues and questions:
- Create an issue in the GitHub repository
- Contact: your-email@example.com

## 🙏 Acknowledgments

- Google Gemini AI for natural language processing
- PandasAI for data visualization
- Flask community for excellent documentation
- React community for frontend tools

---

**Note**: This application is designed for the SALES database schema. Modify the schema definitions in the backend files to adapt it to your specific database structure.
