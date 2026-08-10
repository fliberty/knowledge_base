from langchain_openai import ChatOpenAI

from config.lm_config import lm_config

chat_model = ChatOpenAI(
                model=lm_config.vl_model,
                api_key=lm_config.api_key,
                base_url=lm_config.base_url,
                temperature=lm_config.llm_temperature
            )

messages = [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "详细描述这张图片"
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": "https://ts4.tc.mm.bing.net/th/id/OIP-C.8qzxsRaxMNcJL_a-SVUsIwAAAA?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
                            }
                        }
                    ]
                }
            ]

response = chat_model.invoke(messages)

print(response.content)
