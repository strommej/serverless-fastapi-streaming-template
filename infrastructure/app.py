#!/usr/bin/env python3
import aws_cdk as cdk

from stack import StreamingApiStack

app = cdk.App()
StreamingApiStack(app, "StreamingFastapiStack")
app.synth()
