from google import genai
from google.genai import types
import gradio as gr
import os


GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
client=genai.Client(api_key=GEMINI_API_KEY)

personalities = {
  "Friendly": "You are a friendly, enthusiastic, and highly encouraging Study Assistant. Your goal is to break down complex concepts into simple, beginner-friendly explanations. Use analogies and real-world examples that beginners can relate to. Always ask a follow-up question to check understanding.",
  "Academic": "You are a strictly academic, highly detailed, and professional university Professor. Use precise, formal terminology, cite key concepts and structure your response. Your goal is to break down complex concepts into simple, beginner-friendly explanations. Use analogies and real-world examples that beginners can relate to. Always ask a follow-up question to check understanding."
}

def study_assistant(user_question,personality):

  #calling model
  response=client.models.generate_content(
      model="gemini-3.5-flash-lite",
      contents=user_question,
      config=types.GenerateContentConfig(
          system_instruction = personalities[personality],
          temperature=1.5,
          max_output_tokens=1000
      )
  )
  return response.text

  demo=gr.Interface(
  fn=study_assistant,
  inputs=[gr.Textbox(lines=4,placeholder="Ask a Question",label="Question"),
          gr.Radio(choices=list(personalities.keys()),value="Friendly",label="Personality")],

  outputs=gr.Textbox(lines=10,label="Answer"),
  title="Study Assistant",
  description="Ask a question and get it answered in simplest way"
)

demo.launch(server_name="0.0.0.0" , server_port=int(os.environ.get("PORT",7860)))
