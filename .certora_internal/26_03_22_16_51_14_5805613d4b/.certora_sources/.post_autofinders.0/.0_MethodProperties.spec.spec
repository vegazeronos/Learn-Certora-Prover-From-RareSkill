rule check_integrity_token(env e, method f, calldataarg args){
    mathint totalSupplyBefore = totalSupply(e);

    f(e,args);

    mathint totalSupplyAfter = totalSupply(e);
    if(f.selector == sig:mint(address,uint256).selector){
        assert (totalSupplyBefore <= totalSupplyAfter, "Total Supply After should be more than Total Supply Before");
    }else if(f.selector == sig:burn(uint256).selector){
        assert (totalSupplyBefore >= totalSupplyAfter, "Total Supply After should be less than Total Supply Before");
    }else{
        assert (totalSupplyBefore == totalSupplyAfter, "Total Supply After should be the same Total Supply Before");
    }
}

rule check_integrity_token_without_view_function(env e, method f, calldataarg args) filtered{ f -> !f.isView } {
    mathint totalSupplyBefore = totalSupply(e);

    f(e,args);

    mathint totalSupplyAfter = totalSupply(e);
    if(f.selector == sig:mint(address,uint256).selector){
        assert (totalSupplyBefore <= totalSupplyAfter, "Total Supply After should be more than Total Supply Before");
    }else if(f.selector == sig:burn(uint256).selector){
        assert (totalSupplyBefore >= totalSupplyAfter, "Total Supply After should be less than Total Supply Before");
    }else{
        assert (totalSupplyBefore == totalSupplyAfter, "Total Supply After should be the same Total Supply Before");
    }
}