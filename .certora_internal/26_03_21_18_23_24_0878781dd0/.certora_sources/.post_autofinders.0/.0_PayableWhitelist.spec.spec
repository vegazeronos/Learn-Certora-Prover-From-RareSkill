methods{
    function register() external ;
    function isWhitelisted(address _account) external returns (bool) envfree;
}

rule register_payEthToWhitelist(env e) {
    require !isWhitelisted(e.msg.sender);
    require (nativeBalances[e.msg.sender] >= e.msg.value);

    register@withrevert(e);
    
    assert !lastReverted <=> e.msg.value >= 5 * 10^16 && isWhitelisted(e.msg.sender);
}


// rule check is it revert or not
// the sender is already whitelisted
// the sender’s balance is insufficient
// the sender didn’t transfer enough funds
rule register_check_revert(env e) {
    //precon
    bool wasWhitelisted = isWhitelisted(e.msg.sender);
    mathint balancesBefore = nativeBalances[e.msg.sender];
    
    //action
    register@withrevert(e);

    //post assert
    assert lastReverted <=> (e.msg.value < 5* 10^16 || balancesBefore < 5* 10^16 || wasWhitelisted == true);
}