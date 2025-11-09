# illust-detector

## 起動

```sh
docker compose up
```

## APIの呼び出し

```sh
curl -X POST -F "image=@/Users/miminashi/Downloads/G5OPaqzbIAY6c89.jpg" http://localhost:5080/
```

```sh
curl -s -X POST -F "image=@/Users/miminashi/Downloads/G5OPaqzbIAY6c89.jpg" http://localhost:5080/ | jq .
```

## 応答例

```json
{"class_name":"01_not_illust","score":0.939303457736969,"status":"ok"}
```

```json
{
  "class_name": "01_not_illust",
  "score": 0.939303457736969,
  "status": "ok"
}
```
