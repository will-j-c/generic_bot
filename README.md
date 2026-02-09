# Generic Kraken Exchange Trading Bot
### Introduction

This repo aims to implement a generic platform for coding trading bots using the Kraken futures API. It is the intention that a user can write a signal class and strategy runner logic only, with the remainder of the logic robust enough to handle these signals.

### Requirements
- The bot should run automatically on multiple trading pairs
- The bot should implement specific parameters for a particular strategy per trading pair
- The bot should implement logic to deal with multiple order types (market, stop loss, limit etc.)
- The bot should implement logic to deal with margin management
- The bot should implement logic to deal with position management
- The bot should be able to pull public data from the Kraken API
- The bot should handle errors elegantly
- The bot should send emails to notify errors, trades and periodic summaries of open positions

### Class Diagrams