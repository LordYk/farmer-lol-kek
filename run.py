# -*- coding: utf-8 -*-
import os
import logging
from colorama import Fore
from TwitchChannelPointsMiner import TwitchChannelPointsMiner
from TwitchChannelPointsMiner.logger import LoggerSettings, ColorPalette
from TwitchChannelPointsMiner.classes.Chat import ChatPresence
from TwitchChannelPointsMiner.classes.Settings import Priority, Events, FollowersOrder
from TwitchChannelPointsMiner.classes.entities.Bet import Strategy, BetSettings, Condition, OutcomeKeys, FilterCondition, DelayMode
from TwitchChannelPointsMiner.classes.entities.Streamer import Streamer, StreamerSettings

twitch_miner = TwitchChannelPointsMiner(
    username=os.environ.get("TWITCH_USERNAME"),
    password=os.environ.get("TWITCH_PASSWORD"),
    claim_drops_startup=False,
    priority=[Priority.STREAK, Priority.DROPS, Priority.ORDER],
    enable_analytics=False,
    disable_ssl_cert_verification=False,
    logger_settings=LoggerSettings(
        save=False,
        console_level=logging.INFO,
        emoji=False,
        colored=False,
    ),
)

twitch_miner.mine(
    followers=True,
    followers_order=FollowersOrder.ASC
)
