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

