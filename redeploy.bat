@echo off
set IMAGE_NAME=keti
set CONTAINER_NAME=keti
set TEMP_IMAGE_NAME=%IMAGE_NAME%-temp

echo --- Step 1: Building new temporary image: %TEMP_IMAGE_NAME% ---
docker build -t %TEMP_IMAGE_NAME% .
if %errorlevel% neq 0 (
    echo Docker build failed!
    echo Checking build logs...
    docker logs %TEMP_IMAGE_NAME% 2>nul || echo No logs available for temp image
    pause
    exit /b 1
)

echo.
echo --- Step 2: Stopping and removing existing container: %CONTAINER_NAME% ---
docker stop %CONTAINER_NAME% >nul 2>&1
docker rm %CONTAINER_NAME% >nul 2>&1

echo.
echo --- Step 3: Removing old image: %IMAGE_NAME% ---
docker rmi %IMAGE_NAME% >nul 2>&1

echo.
echo --- Step 4: Tagging temporary image to final name: %IMAGE_NAME% ---
docker tag %TEMP_IMAGE_NAME% %IMAGE_NAME%
if %errorlevel% neq 0 (
    echo Failed to tag image!
    pause
    exit /b 1
)
docker rmi %TEMP_IMAGE_NAME%

echo.
echo --- Step 5: Running new container: %CONTAINER_NAME% ---
docker run -d --name %CONTAINER_NAME% -p 7604:8080 %IMAGE_NAME%
if %errorlevel% neq 0 (
    echo Failed to start container!
    echo Checking container logs...
    docker logs %CONTAINER_NAME% 2>nul || echo No logs available
    pause
    exit /b 1
)

echo.
echo --- Step 6: Waiting for container to start and checking health ---
timeout /t 10 /nobreak >nul
docker ps | findstr %CONTAINER_NAME%
if %errorlevel% neq 0 (
    echo Container is not running! Checking logs...
    docker logs %CONTAINER_NAME%
    pause
    exit /b 1
)

echo.
echo --- Step 7: Testing API connectivity ---
timeout /t 5 /nobreak >nul
powershell -Command "try { $response = Invoke-WebRequest -Uri 'http://localhost:7604/api/stages' -UseBasicParsing -TimeoutSec 10; if ($response.StatusCode -eq 200) { Write-Host 'API test successful!' } else { Write-Host 'API test failed with status:' $response.StatusCode } } catch { Write-Host 'API test failed:' $_.Exception.Message }"

echo.
echo --- Redeployment complete! ---
echo.
echo Application is now running at: http://localhost:7604
echo Admin panel: http://localhost:7604/admin
echo Admin credentials: admin / admin123
echo.
pause