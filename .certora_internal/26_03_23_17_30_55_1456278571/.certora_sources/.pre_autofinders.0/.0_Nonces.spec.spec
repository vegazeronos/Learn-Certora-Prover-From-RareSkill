methods{
    function nonces(address owner) external returns (uint256) envfree;
    function _useNonce(address owner) external returns (uint256) envfree;
    function _useCheckedNonce(address owner, uint256 nonce) external envfree;
}

rule check_nonce_only_increments_bi_implication(method f, env e, calldataarg args)filtered {f -> !f.isView} {
    //precon
    address owner;
    require(nonce(owner) == 0);
    uint256 nonceCounterBefore = nonces(owner);

    //action
    _useCheckedNonce@withrevert(owner, nonceCounterBefore);
    bool useCheckNonceRevert = lastReverted;
    _useNonce@withrevert(owner);
    bool useNonceRevert = lastReverted;

    //postcon
    mathint nonceCounterAfter = nonces(owner);

    //assert
    assert (!useCheckNonceRevert || !useNonceRevert <=> nonceCounterBefore < nonceCounterAfter , "Nonce should only increment and should not failed");
    // conflict because overflow
}

rule check_nonce_only_increments(method f, env e, calldataarg args)filtered {f -> !f.isView} {
    //precon
    address owner;
    require(nonce(owner) == 0);
    uint256 nonceCounterBefore = nonces(owner);

    //action
    _useCheckedNonce@withrevert(owner, nonceCounterBefore);
    _useNonce@withrevert(owner);

    //postcon
    mathint nonceCounterAfter = nonces(owner);

    //assert
    assert (nonceCounterBefore < nonceCounterAfter , "Nonce should only increment");
}

rule check_increment_nonce_never_fails(method f, env e, calldataarg args){
    //precon
    address owner;
    uint256 nonceCounterBefore = nonces(owner);

    //action
    _useCheckedNonce@withrevert(owner, nonceCounterBefore);
    bool useCheckNonceRevert = lastReverted;
    _useNonce@withrevert(owner);
    bool useNonceRevert = lastReverted;


    //postcon
    // mathint nonceCounterAfter = nonces(owner);

    //assert
    assert (!useCheckNonceRevert, "Increment Nonce should not reverted");
    assert (!useNonceRevert, "Increment Nonce should not reverted");
}


// rule check_increment_nonce_no_effect_on_other_nonces(method f, env e, calldataarg args){}


// The nonce only increments 
// Incrementing a nonce never fails
// Incrementing one nonce has no effect on other nonces