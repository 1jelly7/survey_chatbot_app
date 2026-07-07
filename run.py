# uvicorn 서버를 실행하기 위한 진입 파일입니다.
import uvicorn

# 이 파일을 직접 실행했을 때만 서버를 시작합니다.
if __name__ == "__main__":
    # app.main 모듈의 app 객체를 FastAPI 서버로 실행합니다.
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
