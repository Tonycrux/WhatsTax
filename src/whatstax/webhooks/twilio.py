"""Twilio WhatsApp webhook handler."""

from fastapi import APIRouter, Request, Response, status
from fastapi.responses import PlainTextResponse

router = APIRouter()


@router.post("/twilio", response_class=PlainTextResponse)
async def handle_twilio_webhook(request: Request):
    """
    Handle incoming WhatsApp messages from Twilio.
    
    This endpoint receives messages sent to the WhatsApp bot and processes them.
    """
    # TODO: Implement Twilio signature verification
    # TODO: Parse incoming message
    # TODO: Route to appropriate handler (onboarding, transaction, report)
    # TODO: Send response via Twilio
    
    form_data = await request.form()
    
    return Response(
        content="Hello from WhatsApp Tax Assistant!",
        media_type="text/plain",
        status_code=status.HTTP_200_OK,
    )
