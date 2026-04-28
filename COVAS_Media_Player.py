from typing import override

from lib.PluginHelper import PluginHelper
from lib.PluginSettingDefinitions import (
    PluginSettings, SettingsGrid, SelectOption, TextAreaSetting, TextSetting, SelectSetting, NumericalSetting, ToggleSetting, ParagraphSetting
)
from lib.Logger import log
from lib.PluginBase import PluginBase, PluginManifest


# Main plugin class
# This is the class that will be loaded by the PluginManager.
class COVAS_Media_Player(PluginBase):
    def __init__(self, plugin_manifest: PluginManifest):
        super().__init__(plugin_manifest) # If you use event classes, add them to a second parameter here, named event_classes. This is needed for deserialization from covas.db.

        # Define the plugin settings
        # This is the settings that will be shown in the UI for this plugin.
        self.settings_config: PluginSettings | None = PluginSettings(
            key="COVAS_Media_PlayerPlugin",
            label="COVAS Media Player",
            icon="music_note", # Uses Material Icons, like the built-in settings-tabs.
            grids=[
                SettingsGrid(
                    key="library",
                    label="Path to music library",
                    fields=[
                        ToggleSetting(
                            key="library_path",
                            label="Enter a file path...",
                            type="text",
                            readonly = False,
                            placeholder = None,
                            default_value = None
                        ),
                    ]
                ),
            ]
        )
        
    def play_song(self, song, helper): # TODO: Should song be given as a number from a list?
        
        ### TODO: PLAY SONG LOGIC
        
        helper.dispatch_event(PluginEvent(
            plugin_event_name="play_song",
            data={"song_title": "TITLE", "covas_picked": False} ### TODO: Finish
        ))
    
    # The following overrides are optional. Remove them if you don't need them.
    @override
    def on_chat_start(self, helper: PluginHelper):
        library_path = self.settings.get("library_path", "")
        
        # Events
        helper.register_event(
            name="play_song",
            should_reply_check=lambda event: not event.data["covas_picked"],  # COVAS should not respond to a song they just picked
            prompt_generator=lambda event: f"Now playing: {event.data['song_title']}"
        )
        
        log('debug', f"Events registered for {self.plugin_manifest.name}")
        
        # Actions TODO: Add actual functions        
        helper.register_action(
            'covas_media_player_play_song', 
            "Plays a given song",
            {
                "type": "object",
                "properties": {
                    "song_indices": {
                        "type": "array",
                        "items": {"type": "integer"},
                        "description": "Clears the queue and plays the given song indicies in order."
                    }
                },
            },
            self.covas_media_player_get_version,
            'global'
        )

        helper.register_action(
            'covas_media_player_pause_playback',
            "Pauses playback of queue",
            {
                "type": "object",
                "properties": {}
            }, 
            self.covas_media_player_get_version,
            'global'
        )
        
        helper.register_action(
            'covas_media_player_start_playback',
            "Starts playback of existing queue",
            {
                "type": "object",
                "properties": {}
            }, 
            self.covas_media_player_get_version,
            'global'
        )
        
        helper.register_action(
            'covas_media_player_queue_song',
            "Adds a given song to the end of the queue",
            {
                "type": "object",
                "properties": {
                    "song_indices": {
                        "type": "array",
                        "items": {"type": "integer"},
                        "description": "Adds the given song indicies to the end of the queue in order."
                    }
                },
            }, 
            self.covas_media_player_get_version,
            'global'
        )
        
        helper.register_action(
            'covas_media_player_queue_next',
            "Adds a given song next in the queue",
            {
                "type": "object",
                "properties": {
                    "song_indices": {
                        "type": "array",
                        "items": {"type": "integer"},
                        "description": "Adds the given song indicies next in playback in given order."
                    }
                },
            },
            self.covas_media_player_get_version,
            'global'
        )
        
        helper.register_action(
            'covas_media_player_queue_all',
            "Adds all songs to the queue in a random order",
            {
                "type": "object",
                "properties": {}
            }, 
            self.covas_media_player_get_version,
            'global'
        )

        log('debug', f"Actions registered for {self.plugin_manifest.name}")
        
        pass
    
    @override
    def on_chat_stop(self, helper: PluginHelper):
        # Executed when the chat is stopped
        
        ### TODO: Pause playback
        
        pass

    # Actions
    def covas_media_player_get_version(self, args, projected_states) -> str:
        log('info', 'Hello World from COVAS Media Player!')
            
        return f"Currently running COVAS Media Player version {self.plugin_manifest.version}."
