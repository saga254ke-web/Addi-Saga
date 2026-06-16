#!/usr/bin/env python3
"""
Advanced Video Creator - Generate dynamic videos with effects
"""

from moviepy.editor import (
    TextClip, ImageClip, AudioFileClip, 
    concatenate_videoclips, CompositeVideoClip, ColorClip,
    vfx, clips_array
)
from pathlib import Path
import argparse
from datetime import datetime


class AdvancedVideoCreator:
    """Create advanced videos with transitions and effects."""
    
    def __init__(self, fps=24, resolution=(1280, 720)):
        """Initialize video creator.
        
        Args:
            fps: Frames per second
            resolution: (width, height) tuple
        """
        self.fps = fps
        self.resolution = resolution
        self.width, self.height = resolution
    
    def create_welcome_video(self, name: str = "User", output_path: str = "welcome.mp4"):
        """Create a professional welcome video.
        
        Args:
            name: Name to include in welcome
            output_path: Output file path
        """
        duration = 5
        
        # Background with gradient effect
        bg_clip = ColorClip(
            size=self.resolution,
            color=(10, 25, 50)
        ).set_duration(duration)
        
        # Main title
        title_clip = TextClip(
            f"Welcome, {name}!",
            fontsize=90,
            color='#00D4FF',
            font='Arial-Bold',
            method='caption',
            size=(self.width - 100, None)
        ).set_duration(duration).set_position('center')
        
        # Subtitle
        subtitle_clip = TextClip(
            "Ready to create amazing videos?",
            fontsize=50,
            color='#FFFFFF',
            font='Arial'
        ).set_duration(duration).set_position(
            lambda t: ('center', self.height // 2 + 100)
        )
        
        # Footer with timestamp
        footer_clip = TextClip(
            f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M')}",
            fontsize=24,
            color='#888888',
            font='Arial'
        ).set_duration(duration).set_position(
            lambda t: ('center', self.height - 40)
        )
        
        # Composite all clips
        final_clip = CompositeVideoClip(
            [bg_clip, title_clip, subtitle_clip, footer_clip]
        )
        
        # Add fade in effect
        final_clip = final_clip.speedx(1).fadein(0.5)
        
        final_clip.write_videofile(
            output_path,
            fps=self.fps,
            verbose=False,
            logger=None
        )
        print(f"✓ Welcome video created: {output_path}")
    
    def create_countdown_video(self, start: int = 10, output_path: str = "countdown.mp4"):
        """Create a countdown video.
        
        Args:
            start: Start number for countdown
            output_path: Output file path
        """
        clips = []
        
        for i in range(start, 0, -1):
            # Background
            bg = ColorClip(
                size=self.resolution,
                color=(20, 20, 40)
            ).set_duration(1)
            
            # Big number
            number_text = TextClip(
                str(i),
                fontsize=200,
                color='#FF6B6B',
                font='Arial-Bold',
                stroke_color='white',
                stroke_width=3
            ).set_duration(1).set_position('center')
            
            # Composite
            clip = CompositeVideoClip([bg, number_text])
            clips.append(clip)
        
        # Final "GO!" clip
        bg_final = ColorClip(
            size=self.resolution,
            color=(50, 100, 50)
        ).set_duration(2)
        
        go_text = TextClip(
            "GO!",
            fontsize=250,
            color='#00FF00',
            font='Arial-Bold'
        ).set_duration(2).set_position('center')
        
        final_clip = CompositeVideoClip([bg_final, go_text])
        clips.append(final_clip)
        
        # Concatenate all
        video = concatenate_videoclips(clips)
        video.write_videofile(
            output_path,
            fps=self.fps,
            verbose=False,
            logger=None
        )
        print(f"✓ Countdown video created: {output_path}")
    
    def create_quote_video(self, quote: str, author: str = "", duration: int = 5, 
                          output_path: str = "quote.mp4"):
        """Create an inspirational quote video.
        
        Args:
            quote: Quote text
            author: Author of quote
            duration: Video duration
            output_path: Output file path
        """
        # Background
        bg_clip = ColorClip(
            size=self.resolution,
            color=(30, 30, 60)
        ).set_duration(duration)
        
        # Quote text
        quote_clip = TextClip(
            f'"{quote}"',
            fontsize=60,
            color='#FFD700',
            font='Arial-Italic',
            method='caption',
            size=(self.width - 100, None)
        ).set_duration(duration).set_position('center')
        
        clips = [bg_clip, quote_clip]
        
        # Author if provided
        if author:
            author_clip = TextClip(
                f"— {author}",
                fontsize=40,
                color='#FFFFFF',
                font='Arial'
            ).set_duration(duration).set_position(
                lambda t: ('center', self.height // 2 + 150)
            )
            clips.append(author_clip)
        
        final_clip = CompositeVideoClip(clips)
        final_clip = final_clip.fadein(0.3).fadeout(0.3)
        
        final_clip.write_videofile(
            output_path,
            fps=self.fps,
            verbose=False,
            logger=None
        )
        print(f"✓ Quote video created: {output_path}")
    
    def create_split_screen_video(self, left_text: str, right_text: str, 
                                 duration: int = 5, output_path: str = "split.mp4"):
        """Create a split screen video with two sections.
        
        Args:
            left_text: Text for left side
            right_text: Text for right side
            duration: Video duration
            output_path: Output file path
        """
        half_width = self.width // 2
        
        # Left background
        left_bg = ColorClip(
            size=(half_width, self.height),
            color=(20, 40, 80)
        ).set_duration(duration)
        
        # Right background
        right_bg = ColorClip(
            size=(half_width, self.height),
            color=(80, 40, 20)
        ).set_duration(duration)
        
        # Left text
        left_text_clip = TextClip(
            left_text,
            fontsize=40,
            color='#00D4FF',
            font='Arial',
            method='caption',
            size=(half_width - 20, None)
        ).set_duration(duration).set_position((10, self.height // 2 - 50))
        
        # Right text
        right_text_clip = TextClip(
            right_text,
            fontsize=40,
            color='#FF00FF',
            font='Arial',
            method='caption',
            size=(half_width - 20, None)
        ).set_duration(duration).set_position((half_width + 10, self.height // 2 - 50))
        
        # Composite left side
        left_clip = CompositeVideoClip([left_bg, left_text_clip])
        
        # Composite right side
        right_clip = CompositeVideoClip([right_bg, right_text_clip])
        
        # Create split screen
        final_clip = clips_array([[left_clip, right_clip]])
        
        final_clip.write_videofile(
            output_path,
            fps=self.fps,
            verbose=False,
            logger=None
        )
        print(f"✓ Split screen video created: {output_path}")
    
    def create_scroll_credits_video(self, credits_list: list, duration: int = 10, 
                                   output_path: str = "credits.mp4"):
        """Create a scrolling credits video.
        
        Args:
            credits_list: List of credit lines
            duration: Video duration
            output_path: Output file path
        """
        # Background
        bg_clip = ColorClip(
            size=self.resolution,
            color=(10, 10, 20)
        ).set_duration(duration)
        
        # Create credits text
        credits_text = "\n\n".join(credits_list)
        credits_clip = TextClip(
            credits_text,
            fontsize=50,
            color='#FFFFFF',
            font='Arial',
            method='caption',
            size=(self.width - 100, self.height)
        ).set_duration(duration)
        
        # Scroll effect
        def scroll_position(t):
            # Scroll from bottom to top
            y = self.height - (t / duration) * (self.height + 300)
            return ('center', y)
        
        credits_clip = credits_clip.set_position(scroll_position)
        
        final_clip = CompositeVideoClip([bg_clip, credits_clip])
        
        final_clip.write_videofile(
            output_path,
            fps=self.fps,
            verbose=False,
            logger=None
        )
        print(f"✓ Credits video created: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Create advanced videos')
    parser.add_argument('--type', 
                       choices=['welcome', 'countdown', 'quote', 'split', 'credits'],
                       default='welcome',
                       help='Type of video to create')
    parser.add_argument('--name', default='User', help='Name for welcome video')
    parser.add_argument('--start', type=int, default=10, help='Start number for countdown')
    parser.add_argument('--quote', help='Quote text')
    parser.add_argument('--author', help='Quote author')
    parser.add_argument('--left', help='Left text for split screen')
    parser.add_argument('--right', help='Right text for split screen')
    parser.add_argument('--credits', nargs='+', help='Credits list')
    parser.add_argument('--duration', type=int, default=5, help='Video duration in seconds')
    parser.add_argument('--output', help='Output file path')
    
    args = parser.parse_args()
    creator = AdvancedVideoCreator()
    
    if args.type == 'welcome':
        output = args.output or 'welcome.mp4'
        creator.create_welcome_video(args.name, output)
    
    elif args.type == 'countdown':
        output = args.output or 'countdown.mp4'
        creator.create_countdown_video(args.start, output)
    
    elif args.type == 'quote':
        if not args.quote:
            print("Error: --quote required for quote videos")
            return
        output = args.output or 'quote.mp4'
        creator.create_quote_video(args.quote, args.author, args.duration, output)
    
    elif args.type == 'split':
        if not args.left or not args.right:
            print("Error: --left and --right required for split screen videos")
            return
        output = args.output or 'split.mp4'
        creator.create_split_screen_video(args.left, args.right, args.duration, output)
    
    elif args.type == 'credits':
        if not args.credits:
            print("Error: --credits required for credits videos")
            return
        output = args.output or 'credits.mp4'
        creator.create_scroll_credits_video(args.credits, args.duration, output)


if __name__ == '__main__':
    main()
