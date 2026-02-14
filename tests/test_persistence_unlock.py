import pytest
from unittest.mock import MagicMock, patch
from lib.persistence import unlock_vault, is_vault_encrypted
import lib.persistence as persistence

def test_unlock_vault_activates_secrets():
    """Verify unlock_vault calls SecretsStore.unlock and sets global flag."""
    
    # Reset global state
    persistence._IS_VAULT_UNLOCKED = False
    
    # Mock Secrets Store
    mock_store = MagicMock()
    mock_store.unlock.return_value = True
    
    with patch("lib.secrets_store.get_store", return_value=mock_store), \
         patch("pathlib.Path.exists", return_value=False): # Mock vault.aes missing
        
        # We need mock for secrets.enc existence to trigger 'is_vault_encrypted' check at end?
        # Actually unlock_vault calls unlock() on store regardless?
        # Let's check logic:
        # unlock_vault:
        #   store.unlock(pass)
        #   if enc_file.exists(): ...
        #   else: if success: _IS_VAULT_UNLOCKED=True
        
        res = unlock_vault("mypass")
        
        # Verify call
        mock_store.unlock.assert_called_with("mypass")
        
        # Verify success
        assert res is True
        assert persistence._IS_VAULT_UNLOCKED is True

def test_unlock_vault_fails_with_bad_pass():
    """Verify unlock_vault returns False if secrets unlock fails."""
    
    persistence._IS_VAULT_UNLOCKED = False
    
    mock_store = MagicMock()
    mock_store.unlock.return_value = False
    
    mock_store.unlock.return_value = False
    
    with patch("lib.secrets_store.get_store", return_value=mock_store), \
         patch("lib.persistence.is_vault_encrypted", return_value=True):
         
        res = unlock_vault("badpass")
        
        mock_store.unlock.assert_called_with("badpass")
        assert res is False
        assert persistence._IS_VAULT_UNLOCKED is False
