"""Shared pytest fixtures for testing."""

import os
import tempfile
import shutil
from pathlib import Path
from typing import Generator
import pytest
import numpy as np
from PIL import Image


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Create a temporary directory for testing."""
    temp_dir = Path(tempfile.mkdtemp())
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir)


@pytest.fixture
def sample_image() -> np.ndarray:
    """Create a sample test image."""
    return np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)


@pytest.fixture
def sample_stereo_pair(temp_dir: Path) -> tuple[Path, Path]:
    """Create a sample stereo image pair for testing."""
    left_img = np.random.randint(0, 255, (100, 200, 3), dtype=np.uint8)
    right_img = np.random.randint(0, 255, (100, 200, 3), dtype=np.uint8)
    
    left_path = temp_dir / "left.jpg"
    right_path = temp_dir / "right.jpg"
    
    Image.fromarray(left_img).save(left_path)
    Image.fromarray(right_img).save(right_path)
    
    return left_path, right_path


@pytest.fixture
def sample_flow_data() -> tuple[np.ndarray, np.ndarray]:
    """Create sample optical flow data (u, v components)."""
    u = np.random.randn(100, 200).astype(np.float32)
    v = np.random.randn(100, 200).astype(np.float32)
    return u, v


@pytest.fixture
def sample_video_list(temp_dir: Path) -> Path:
    """Create a sample video list file for testing."""
    video_list = temp_dir / "video_list.txt"
    with open(video_list, 'w') as f:
        f.write("video1.mp4\n")
        f.write("video2.mp4\n")
        f.write("video3.mp4\n")
    return video_list


@pytest.fixture
def mock_args():
    """Create mock command line arguments for testing."""
    class MockArgs:
        def __init__(self):
            self.videoListPath = "/path/to/videos"
            self.fpsSingle = 2
            self.raw = "/path/to/raw"
            self.outLeft = "/path/to/left"
            self.outRight = "/path/to/right"
            self.txtList = "/path/to/list.txt"
            self.paddingAR = 0
            self.paddingAR_side = 0
            self.flip = False
    
    return MockArgs()


@pytest.fixture
def sample_disparity_map() -> np.ndarray:
    """Create a sample disparity map for testing."""
    return np.random.rand(100, 200).astype(np.float32)


@pytest.fixture
def sample_uncertainty_map() -> np.ndarray:
    """Create a sample uncertainty map for testing."""
    return np.random.rand(100, 200).astype(np.float32)


@pytest.fixture(autouse=True)
def cleanup_test_files():
    """Automatically cleanup any test files created during tests."""
    yield
    # Cleanup any temporary files that might have been created
    test_files = ["test_output.jpg", "test_flow.flo", "test_disparity.pfm"]
    for filename in test_files:
        if os.path.exists(filename):
            os.remove(filename)