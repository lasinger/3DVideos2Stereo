"""Validation tests to ensure the testing infrastructure is working correctly."""

import pytest
import numpy as np
from pathlib import Path


def test_pytest_is_working():
    """Basic test to verify pytest is working."""
    assert True


def test_numpy_dependency():
    """Test that numpy is available and working."""
    arr = np.array([1, 2, 3])
    assert arr.sum() == 6


def test_fixtures_are_working(temp_dir, sample_image):
    """Test that our custom fixtures are working."""
    # Test temp_dir fixture
    assert isinstance(temp_dir, Path)
    assert temp_dir.exists()
    
    # Test sample_image fixture
    assert isinstance(sample_image, np.ndarray)
    assert sample_image.shape == (100, 100, 3)


def test_stereo_fixtures(sample_stereo_pair, temp_dir):
    """Test stereo image pair fixtures."""
    left_path, right_path = sample_stereo_pair
    assert left_path.exists()
    assert right_path.exists()
    assert left_path.parent == temp_dir
    assert right_path.parent == temp_dir


def test_flow_fixtures(sample_flow_data):
    """Test optical flow data fixtures."""
    u, v = sample_flow_data
    assert isinstance(u, np.ndarray)
    assert isinstance(v, np.ndarray)
    assert u.shape == v.shape


def test_mock_args_fixture(mock_args):
    """Test mock arguments fixture."""
    assert hasattr(mock_args, 'videoListPath')
    assert hasattr(mock_args, 'fpsSingle')
    assert mock_args.fpsSingle == 2


@pytest.mark.unit
def test_unit_marker():
    """Test that unit marker is working."""
    assert True


@pytest.mark.integration
def test_integration_marker():
    """Test that integration marker is working."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test that slow marker is working."""
    assert True


class TestClassExample:
    """Example test class to verify class-based tests work."""
    
    def test_class_method(self):
        """Test that class-based tests work."""
        assert 1 + 1 == 2