# VanhGPT - Agentic RAG Chatbot System

## 📖 Giới thiệu

VanhGPT là một hệ thống chatbot thông minh sử dụng kiến trúc RAG (Retrieval-Augmented Generation) kết hợp với OpenAI GPT và các kỹ thuật AI tiên tiến. Hệ thống có thể trả lời câu hỏi về sản phẩm điện thoại thông qua việc tìm kiếm thông tin từ cơ sở dữ liệu và sinh câu trả lời tự nhiên.

## ✨ Tính năng chính

- **RAG (Retrieval-Augmented Generation)**: Tìm kiếm thông tin từ cơ sở dữ liệu và sinh câu trả lời dựa trên ngữ cảnh
- **Semantic Router**: Định tuyến thông minh giữa các loại câu hỏi (sản phẩm, trò chuyện thường)
- **Reflection**: Xử lý ngữ cảnh hội thoại để tạo câu hỏi độc lập
- **Đa embedding models**: Hỗ trợ cả OpenAI và SentenceTransformer embeddings
- **Giao diện web**: UI thân thiện với người dùng
- **Quản lý người dùng**: Đăng ký, đăng nhập và lưu trữ cuộc hội thoại
- **Docker support**: Triển khai dễ dàng với Docker

## 🛠️ Công nghệ sử dụng

- **Backend**: Flask (Python)
- **AI/ML**: OpenAI GPT, SentenceTransformers, NumPy
- **Database**: MongoDB
- **Frontend**: HTML, CSS, JavaScript
- **Containerization**: Docker, Docker Compose
- **Embeddings**:
  - OpenAI text-embedding-3-small
  - Vietnamese SBERT (keepitreal/vietnamese-sbert)

## 🏗️ Kiến trúc hệ thống

```
├── backend.py              # Main Flask application
├── rag/                    # RAG core functionality
│   └── core.py            # RAG implementation
├── embeddings/            # Embedding models
│   ├── base.py           # Base embedding interface
│   ├── openai.py         # OpenAI embeddings
│   └── sentenceTransformer.py # SentenceTransformer embeddings
├── semantic_router/       # Intelligent routing
│   ├── router.py         # Router implementation
│   ├── route.py          # Route definitions
│   └── samples.py        # Training samples
├── reflection/            # Context processing
│   └── core.py           # Reflection implementation
├── format_api/           # OpenAI client wrapper
│   └── openai_client.py  # Client implementation
├── templates/            # HTML templates
│   └── main.html         # Main UI
└── static/              # Static assets
    ├── main.css         # Styles
    ├── main.js          # Frontend logic
    └── *.png            # Images
```

## 🚀 Cài đặt và chạy

### Yêu cầu hệ thống

- Python 3.9+
- MongoDB
- Docker (tùy chọn)
- OpenAI API key

### Cài đặt với Docker (Khuyến nghị)

1. **Clone repository**:

```bash
git clone <repository-url>
cd Agentic-RAG-OPENAI
```

2. **Cấu hình biến môi trường**:

   - Sửa file `docker-compose.yml`
   - Thay `your_openai_api_key_here` bằng OpenAI API key của bạn

3. **Chạy với Docker Compose**:

```bash
docker-compose up --build
```

4. **Truy cập ứng dụng**:
   - Mở browser và truy cập: `http://localhost:5000`

### Cài đặt thủ công

1. **Clone repository**:

```bash
git clone <repository-url>
cd Agentic-RAG-OPENAI
```

2. **Cài đặt dependencies**:

```bash
pip install -r requirements.txt
```

3. **Tạo file `.env`**:

```env
MONGODB_URI=mongodb+srv://your-mongodb-uri
DB_NAME=your_database_name
DB_COLLECTION_PRODUCT=your_product_collection
DB_COLLECTION_USERS=users
DB_COLLECTION_CONVERSATIONS=conversations
DB_COLLECTION_MESSAGES=messages
SECRET_KEY=your_secret_key
OPEN_AI_KEY=your_openai_api_key
OPEN_AI_EMBEDDING_MODEL=text-embedding-3-small
EMBEDDING_MODEL=keepitreal/vietnamese-sbert
```

4. **Chạy ứng dụng**:

```bash
python backend.py
```

## 📊 Cấu trúc dữ liệu MongoDB

### Collection Products

```json
{
  "_id": ObjectId,
  "name": "Tên sản phẩm",
  "description": "Mô tả sản phẩm",
  "price": "Giá",
  "specifications": "Thông số kỹ thuật",
  "embedding": [float array] // Vector embedding
}
```

### Collection Users

```json
{
  "_id": ObjectId,
  "username": "string",
  "email": "string",
  "password": "hashed_password",
  "created_at": "datetime"
}
```

### Collection Conversations

```json
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "title": "string",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

## 🔧 Cấu hình

### Semantic Router

Hệ thống sử dụng semantic router để phân loại câu hỏi:

- **Products route**: Câu hỏi về sản phẩm điện thoại
- **Chitchat route**: Trò chuyện thường ngày

### Embedding Models

- **Vietnamese SBERT**: Cho semantic routing và RAG
- **OpenAI Embeddings**: Tùy chọn thay thế

## 🎯 Sử dụng

1. **Đăng ký/Đăng nhập**: Tạo tài khoản hoặc đăng nhập
2. **Bắt đầu cuộc trò chuyện**: Click "Cuộc trò chuyện mới"
3. **Đặt câu hỏi**: Hỏi về sản phẩm điện thoại hoặc trò chuyện thường
4. **Nhận phản hồi**: Hệ thống sẽ tự động định tuyến và trả lời phù hợp

## 🔍 API Endpoints

### Authentication

- `POST /api/register` - Đăng ký người dùng mới
- `POST /api/login` - Đăng nhập
- `POST /api/logout` - Đăng xuất

### Chat

- `POST /api/chat` - Gửi tin nhắn và nhận phản hồi
- `GET /api/conversations` - Lấy danh sách cuộc hội thoại
- `POST /api/conversations` - Tạo cuộc hội thoại mới
- `GET /api/conversations/<id>/messages` - Lấy tin nhắn trong cuộc hội thoại
